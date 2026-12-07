import tkinter as tk
import rclpy


class FSMVisualizer:

    def __init__ (self, root, node):

        self.root = root
        self.node = node

        self.root.title ("JUBILEE | Autonomous Command System")
        self.root.geometry ("900x750")
        self.root.configure (bg = "#111118")

        tk.Label (
            root,
            text = "JUBILEE",
            font = ("Arial", 30, "bold"),
            bg = "#111118",
            fg = "#c084fc"
        ).pack (pady = 10)

        tk.Label (
            root,
            text = "AUTONOMOUS COMMAND SYSTEM",
            font = ("Arial", 12),
            bg = "#111118",
            fg = "white"
        ).pack ()

        self.status = tk.Label (
            root,
            font = ("Arial", 14, "bold"),
            bg = "#111118",
            fg = "white"
        )

        self.status.pack (pady = 15)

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

        self.colors = {
            "READY": "#64748b",
            "DRIVING": "#16a34a",
            "SLOWING": "#ca8a04",
            "STOPPED": "#ea580c",
            "EMERGENCY": "#dc2626",
            "PAUSED": "#9333ea"
        }

        self.render_diagram ()
        self.render_controls ()

        self.log = tk.Text (
            root,
            height = 7,
            width = 100,
            bg = "#08080e",
            fg = "#86efac",
            font = ("Courier", 10)
        )

        self.log.pack (pady = 15)

        self.root.protocol (
            "WM_DELETE_WINDOW", self.shutdown
        )

        self.update ()

    def render_diagram (self):

        transitions = [
            ("READY", "DRIVING"),
            ("DRIVING", "SLOWING"),
            ("DRIVING", "STOPPED"),
            ("SLOWING", "STOPPED"),
            ("STOPPED", "DRIVING"),
            ("SLOWING", "DRIVING"),
            ("DRIVING", "EMERGENCY"),
            ("SLOWING", "EMERGENCY"),
            ("DRIVING", "PAUSED"),
            ("PAUSED", "DRIVING")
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

    def render_controls (self):

        tk.Label (
            self.root,
            text = "SIMULATED ENVIRONMENTAL SCENARIOS",
            bg = "#111118",
            fg = "#c084fc"
        ).pack (pady = 5)

        controls = tk.Frame (
            self.root, bg = "#111118"
        )

        controls.pack ()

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

        for state, item in self.nodes.items ():

            active = state == self.node.state.name

            self.canvas.itemconfigure (
                item,
                fill = self.colors [state] if active else "#252535",
                outline = "white" if active else "#64748b",
                width = 3 if active else 1
            )

    def update (self):

        rclpy.spin_once (
            self.node, timeout_sec = 0.0
        )

        self.highlight_state ()

        self.status.configure (
            text = (
                f"{self.node.state.name} | "
                f"{self.node.speed:.1f} m/s | "
                f"{self.node.reason}"
            )
        )

        self.log.delete ("1.0", tk.END)

        self.log.insert (
            tk.END,
            "\n".join (self.node.history [-7:])
        )

        self.root.after (50, self.update)

    def shutdown (self):

        self.node.timer.cancel ()
        self.node.motion.stop ()
        self.root.destroy ()