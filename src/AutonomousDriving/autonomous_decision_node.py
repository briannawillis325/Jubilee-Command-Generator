from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime

from vehicle_state import VehicleState
from motion_controller import MotionController

class AutonomousDecisionNode (Node):

    def __init__ (self):
        super ().__init__ ("jubilee_autonomy")

        self.state = VehicleState.READY
        self.motion = MotionController (self)

        self.state_pub = self.create_publisher (
            String, "/vehicle_state", 10
        )

        self.enabled = False
        self.paused = False
        self.emergency = False

        self.sensor_valid = True
        self.distance = 20.0
        self.traffic_light = "GREEN"

        self.speed = 0.0
        self.reason = "System initialized"
        self.history = []

        self.timer = self.create_timer (
            0.1, self.transition_state
        )

    def evaluate_conditions (self):

        if self.emergency or not self.sensor_valid:
            self.emergency = True
            return VehicleState.EMERGENCY, 0.0, "Emergency condition"

        if not self.enabled:
            return VehicleState.READY, 0.0, "Awaiting initialization"

        if self.paused:
            return VehicleState.PAUSED, 0.0, "Simulation paused"

        if self.traffic_light == "RED":
            return VehicleState.STOPPED, 0.0, "Red traffic light"

        if self.distance <= 1.0:
            return VehicleState.STOPPED, 0.0, "Obstacle detected"

        if self.distance <= 3.0:
            return VehicleState.SLOWING, 0.2, "Obstacle approaching"

        return VehicleState.DRIVING, 0.5, "Clear road"

    def transition_state (self):

        next_state, speed, reason = self.evaluate_conditions ()

        if next_state != self.state:

            timestamp = datetime.now ().strftime ("%H:%M:%S")

            event = (
                f"{timestamp} | {self.state.name} -> "
                f"{next_state.name} | {reason}"
            )

            self.history.append (event)
            self.get_logger ().info (event)

        self.state = next_state
        self.speed = speed
        self.reason = reason

        self.motion.execute (speed)
        self.publish_state ()

    def publish_state (self):
        msg = String ()
        msg.data = self.state.name
        self.state_pub.publish (msg)

    def reset (self):
        self.enabled = False
        self.paused = False
        self.emergency = False
        self.sensor_valid = True
        self.distance = 20.0
        self.traffic_light = "GREEN"