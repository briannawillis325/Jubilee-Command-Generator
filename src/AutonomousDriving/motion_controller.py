from geometry_msgs.msg import Twist

class MotionController:

    def __init__ (self, node):
        self.publisher = node.create_publisher (
            Twist, "/cmd_vel", 10
        )

    def execute (self, linear = 0.0, angular = 0.0):
        msg = Twist ()
        msg.linear.x = float (linear)
        msg.angular.z = float (angular)
        self.publisher.publish (msg)

    def forward (self, speed = 0.5):
        self.execute (speed)

    def reverse (self):
        self.execute (-0.5)

    def stop (self):
        self.execute (0.0)

    def turn_left (self):
        self.execute (0.3, 0.2)

    def turn_right (self):
        self.execute (0.3, -0.2)