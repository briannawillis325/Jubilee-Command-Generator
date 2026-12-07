import tkinter as tk
import rclpy
import time

from autonomous_decision_node import AutonomousDecisionNode
from fsm_visualizer import FSMVisualizer

def main ():

    rclpy.init ()
    node = AutonomousDecisionNode ()

    try:
        root = tk.Tk ()
        FSMVisualizer (root, node)
        root.mainloop ()

    finally:
        if rclpy.ok ():
            node.timer.cancel ()
            node.motion.stop ()
            time.sleep (0.1)

        node.destroy_node ()

        if rclpy.ok ():
            rclpy.shutdown ()

if __name__ == "__main__":
    main ()