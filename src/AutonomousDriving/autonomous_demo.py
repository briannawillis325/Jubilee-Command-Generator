cat > src/jubilee_autonomy/jubilee_autonomy/autonomous_demo.py <<'PY'
import tkinter as tk
import rclpy
import time
from enum import Enum
from datetime import datetime
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String


class VehicleState (Enum):
    READY = "READY"
    DRIVING = "DRIVING"
    SLOWING = "SLOWING"
    STOPPED = "STOPPED"
    EMERGENCY = "EMERGENCY"
    PAUSED = "PAUSED"


class MotionController:

    def __init__ (self, node):
        self.publisher = node.create_publisher (
            Twist, "/cmd_vel", 10
        )

    def execute (self, speed, angular = 0.0):
        msg = Twist ()
        msg.linear.x = float (speed)
        msg.angular.z = float (angular)
        self.publisher.publish (msg)

    def stop (self):
        self.execute (0.0)


class AutonomousDecisionNode (Node):

    def __init__ (self):
        super ().__init__ ("jubilee_autonomy")

        self.state = VehicleState.READY
        self.motion = MotionController (self)

        self.state_pub = self.create_publisher (
            String, "/vehicle_state", 10
        )

        self.enabled = False
        self.emergency = False
        self.paused = False
        self.sensor_valid = True
        self.distance = 20.0
        self.traffic_light = "GREEN"
        self.speed = 0.0
        self.reason = "System initialized"
        self.history = []

    def evaluate_conditions (self):

        if self.emergency or not self.sensor_valid:
            self.emergency = True
            return VehicleState.EMERGENCY, 0.0, "Emergency / sensor failure"

        if not self.enabled:
            return VehicleState.READY, 0.0, "Awaiting initialization"

        if self.paused:
            return VehicleState.PAUSED, 0.0, "System paused"

        if self.traffic_light == "RED":
            return VehicleState.STOPPED, 0.0, "Red traffic light"

        if self.distance <= 1.0:
            return VehicleState.STOPPED, 0.0, "Obstacle detected"

        if self.distance <= 3.0:
            return VehicleState.SLOWING, 0.2, "Obstacle approaching"

        return VehicleState.DRIVING, 0.5, "Clear driving environment"

    def transition_state (self):

        next_state, speed, reason = self.evaluate_conditions ()

        if next_state != self.state:

            event = (
                f"{datetime.now ().strftime ('%H:%M:%S')} | "
                f"{self.state.name} -> {next_state.name} | {reason}"
            )

            self.history.append (event)
            self.get_logger ().info (event)

        self.state = next_state
        self.speed = speed
        self.reason = reason

        self.motion.execute (speed)

        msg = String ()
        msg.data = self.state.name
        self.state_pub.publish (msg)

    def reset (self):
        self.enabled = False
        self.emergency = False
        self.paused = False
        self.sensor_valid = True
        self.distance = 20.0
        self.traffic_light = "GREEN"


class FSMVisualizer:

    def __init__ (self, root, node):

        self.root = root
        self.node = node

        root.title ("JUBILEE | Autonomous Command System")
        root.geometry ("900x780")
        root.configure (bg = "#111118")

        tk.Label (
            root,
            text = "JUBILEE",
            font = ("Arial", 30, "bold"),
            bg = "#111118",
            fg = "#c084fc"
        ).pack (pady = 10)

        tk.Label (
            root,
            text = "AUTONOMOUS COMMAND SYSTEM | FSM",
            font = ("Arial", 12),
            bg = "#111118",
            fg = "white"
        ).pack ()

        self.status = tk.Label (
            root,
            text = "",
            font = ("Arial", 15, "bold"),
            bg = "#111118",
            fg = "white"
        )

        self.status.pack (pady = 10)

        self.canvas = tk.Canvas (
            root,
            width = 820,
            height = 280,
            bg = "#111118",
            highlightthickness = 0
        )

        self.canvas.pack ()

        self.nodes = {}
        self.positions = {
            "READY": (410, 35),
            "DRIVING": (410, 130),
            "SLOWING": (140, 130),
            "STOPPED": (680, 130),
            "EMERGENCY": (140, 235),
            "PAUSED": (680, 235)
        }

        transitions = [
            ("READY", "DRIVING"),
            ("DRIVING", "SLOWING"),
            ("DRIVING", "STOPPED"),
            ("SLOWING", "STOPPED"),
            ("SLOWING", "EMERGENCY"),
            ("DRIVING", "EMERGENCY"),
            ("DRIVING", "PAUSED")
        ]

        for start, end in transitions:

            x1, y1 = self.positions [start]
            x2, y2 = self.positions [end]

            self.canvas.create_line (
                x1, y1, x2, y2,
                fill = "#64748b",
                width = 2,
                arrow = tk.LAST
            )

        for state, (x, y) in self.positions.items ():

            item = self.canvas.create_rectangle (
                x - 90, y - 25,
                x + 90, y + 25,
                fill = "#252535",
                outline = "#64748b",
                width = 2
            )

            self.canvas.create_text (
                x, y,
                text = state,
                fill = "white",
                font = ("Arial", 12, "bold")
            )

            self.nodes [state] = item

        tk.Label (
            root,
            text = "SYNTHETIC ENVIRONMENTAL SCENARIOS",
            bg = "#111118",
            fg = "#a78bfa"
        ).pack (pady = 5)

        controls = tk.Frame (root, bg = "#111118")
        controls.pack (pady = 5)

        buttons = [
            ("START", self.start),
            ("CLEAR ROAD", self.clear),
            ("OBSTACLE NEAR", self.near),
            ("OBSTACLE CLOSE", self.close_obstacle),
            ("RED LIGHT", self.red),
            ("GREEN LIGHT", self.green),
            ("PAUSE / RESUME", self.pause),
            ("SENSOR FAILURE", self.failure),
            ("EMERGENCY STOP", self.emergency),
            ("RESET", self.node.reset)
        ]

        for i, (label, command) in enumerate (buttons):

            tk.Button (
                controls,
                text = label,
                command = command,
                width = 22,
                bg = "#991b1b" if label == "EMERGENCY STOP" else "#29293d",
                fg = "white",
                font = ("Arial", 10, "bold")
            ).grid (
                row = i // 3,
                column = i % 3,
                padx = 5,
                pady = 5
            )

        self.log = tk.Text (
            root,
            height = 8,
            width = 100,
            bg = "#08080e",
            fg = "#86efac",
            font = ("Courier", 10)
        )

        self.log.pack (pady = 10)

        self.update ()
        root.protocol ("WM_DELETE_WINDOW", self.shutdown)

    def start (self):
        self.node.enabled = True

    def clear (self):
        self.node.distance = 20.0

    def near (self):
        self.node.distance = 2.0

    def close_obstacle (self):
        self.node.distance = 0.5

    def red (self):
        self.node.traffic_light = "RED"

    def green (self):
        self.node.traffic_light = "GREEN"

    def pause (self):
        self.node.paused = not self.node.paused

    def failure (self):
        self.node.sensor_valid = False

    def emergency (self):
        self.node.emergency = True

    def highlight_state (self):

        colors = {
            "READY": "#64748b",
            "DRIVING": "#15803d",
            "SLOWING": "#a16207",
            "STOPPED": "#c2410c",
            "EMERGENCY": "#b91c1c",
            "PAUSED": "#7e22ce"
        }

        for state, item in self.nodes.items ():

            active = state == self.node.state.name

            self.canvas.itemconfigure (
                item,
                fill = colors [state] if active else "#252535",
                outline = "#ffffff" if active else "#64748b",
                width = 3 if active else 1
            )

    def update (self):

        rclpy.spin_once (self.node, timeout_sec = 0.0)

        self.node.transition_state ()
        self.highlight_state ()

        self.status.configure (
            text = (
                f"{self.node.state.name} | "
                f"{self.node.speed:.1f} m/s commanded | "
                f"{self.node.reason}"
            )
        )

        self.log.delete ("1.0", tk.END)
        self.log.insert (
            tk.END,
            "\n".join (self.node.history [-8:])
        )

        self.root.after (100, self.update)

    def shutdown (self):
        self.node.motion.stop ()
        time.sleep (0.1)
        self.root.destroy ()


def main ():

    rclpy.init ()
    node = AutonomousDecisionNode ()

    try:
        root = tk.Tk ()
        FSMVisualizer (root, node)
        root.mainloop ()

    finally:
        node.motion.stop ()
        time.sleep (0.1)
        node.destroy_node ()
        rclpy.shutdown ()


if __name__ == "__main__":
    main ()
PY