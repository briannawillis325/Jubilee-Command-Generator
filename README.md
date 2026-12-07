# Jubilee: Autonomous Vehicle System

Jubilee is a simulated autonomous vehicular system designed to demonstrate sensory processing, autonomous decision-making, vehicular motion control, and real-time behavioral visualization through ROS 2 Jazzy and Gazebo Harmonic.

Jubilee utilizes a brownfield engineering approach, leveraging existing software infrastructure, simulation environments, and open-source packages to develop an autonomous vehicular system. Rather than developing each component from scratch, the project extends existing ROS 2 and Gazebo implementations through custom sensory processing, autonomous decision-making, and real-time behavioral visualization.

## Development Methodologies
- Brownfield Engineering
- Object-Oriented Programming (OOP)
- UML Model-Driven Development
- Component-Based Software Engineering (CBSE)
- Incremental Development and Integration
- Interlanguage Interoperability
- Scenario-Based Testing

## Project Architecture
```
Jubilee-Command/
├── README.md
├── docs/
│   ├── requirements.md
│   ├── component_diagram.md
│   ├── class_diagram.md
│   ├── state_machine_diagram.md
│   └── development_log.md
├── models/
│   └── jubilee/
│       ├── model.config
│       ├── model.sdf
│       ├── meshes/
│       └── materials/
├── worlds/
│   └── jubilee_world.sdf
├── config/
│   └── bridge.yaml
├── src/
│   ├── jubilee_autonomy/
│   │   ├── package.xml
│   │   ├── setup.py
│   │   ├── setup.cfg
│   │   ├── resource/
│   │   │   └── jubilee_autonomy
│   │   ├── launch/
│   │   │   └── jubilee.launch.py
│   │   └── jubilee_autonomy/
│   │       ├── __init__.py
│   │       ├── vehicle_state.py
│   │       ├── motion_controller.py
│   │       ├── autonomous_decision_node.py
│   │       ├── fsm_visualizer.py
│   │       └── event_logger.py
│   └── jubilee_perception/
│       ├── package.xml
│       ├── CMakeLists.txt
│       └── src/
│           └── sensory_input_node.cpp
├── tests/
│   ├── test_scenarios.md
│   └── test_results.md
└── assets/
    ├── screenshots/
    └── demonstrations/
```

## System Examples

The simulated vehicle is designed to respond to environmental conditions such as:
- Traffic lights and road signs
- Obstacles in the road
- Speed and distance from other vehicles
- Weather or road conditions
- Emergency situations
- Missing, invalid, or conflicting sensor information

## Functional Requirements
- Starting and stopping the simulation
- Creating or selecting different driving scenarios
- Simulating sensor/environmental data
- Analyzing the information received
- Making appropriate driving decisions
- Simulating vehicle actions such as driving, stopping, braking, turning, or changing lanes
- Handling unexpected, missing, or invalid information
- Handling emergency situations
- Displaying the current vehicle/system status
- Recording important events and decisions

## Nonfunctional Requirements
- Usability: The system should be easy to understand and use.
- Performance: The system should respond to simulated events quickly.
- Reliability: The system should continue operating appropriately when possible.
- Safety: When the system is uncertain about a situation, it should choose a safe response.
- Maintainability: The software should be organized into understandable and manageable components.
- Portability: The system should run on the operating systems/platforms specified by your project team.
- Testability: The system should be designed so that its major functions can be tested.

## Testing
This project will create and demonstrate multiple test scenarios. The tests include both normal driving situations and unexpected/emergency situations. 
Examples include: 
- Red traffic light 
- Pedestrian crossing 
- Obstacle detection 
- Vehicle approaching too closely 
- Emergency stop 
- Sensor failure 
- Missing or conflicting sensor information
Scenario implementation and observed results will be documented incrementally in the tests directory.

## Setup Instructions

The following instructions assume ROS 2 Jazzy and Gazebo Harmonic are already installed.

Initialize the ROS 2 environment:

```bash
source /opt/ros/jazzy/setup.bash
```

Install additional dependencies if necessary:

```bash
sudo apt install -y python3-tk ros-jazzy-ros-gz-bridge
```

Navigate to the project directory:

```bash
cd ~/Jubilee-Command-Generator
```

Verify Python dependencies:

```bash
/usr/bin/python3 -c "import rclpy; import tkinter; from geometry_msgs.msg import Twist; print('Dependencies verified')"
```

Validate Python source code:

```bash
/usr/bin/python3 -m py_compile src/AutonomousDriving/*.py
```

## System Execution

The system requires three concurrent terminal sessions.

### Terminal 1: Gazebo Physics Simulation

```bash
cd ~/Jubilee-Command-Generator
source /opt/ros/jazzy/setup.bash
gz sim -r worlds/jubilee_world.sdf
```

### Terminal 2: ROS 2–Gazebo Communication Bridge

```bash
source /opt/ros/jazzy/setup.bash

ros2 run ros_gz_bridge parameter_bridge \
'/model/vehicle_blue/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist' \
--ros-args -r /model/vehicle_blue/cmd_vel:=/cmd_vel
```

### Terminal 3: Autonomous Command System

```bash
cd ~/Jubilee-Command-Generator
source /opt/ros/jazzy/setup.bash

/usr/bin/python3 src/AutonomousDriving/main.py
```

Select START within the graphical interface to initialize autonomous vehicular motion.

## Manual Command Generator

Open `index.html` in a web browser to access the HTML, CSS, and JavaScript motor command generator.

Manual and autonomous velocity commands should not be published simultaneously.

## Communication Verification

Verify ROS 2 publishers and subscribers:

```bash
ros2 topic info /cmd_vel -v
```

Monitor vehicular motion commands:

```bash
ros2 topic echo /cmd_vel
```

Monitor behavioral state information:

```bash
ros2 topic echo /vehicle_state
```

Monitor Gazebo command reception:

```bash
gz topic -e -t /model/vehicle_blue/cmd_vel
```

## Autonomous Driving Scenarios

| Scenario | Behavioral State | Commanded Velocity |
|---|---|---|
| System initialization | READY | 0.0 m/s |
| Clear road | DRIVING | 0.5 m/s |
| Obstacle approaching | SLOWING | 0.2 m/s |
| Obstacle detected | STOPPED | 0.0 m/s |
| Red traffic light | STOPPED | 0.0 m/s |
| Emergency condition | EMERGENCY | 0.0 m/s |
| Pause | PAUSED | 0.0 m/s |

## System Shutdown

1. Select EMERGENCY STOP within the graphical interface.
2. Close the autonomous command system.
3. Terminate the ROS 2–Gazebo bridge using Ctrl+C.
4. Terminate the Gazebo simulation using Ctrl+C.

## Current Implementation Limitations

The current implementation supports rule-based autonomous decision-making using synthetic environmental inputs and physics-based vehicular motion execution.

Custom vehicle mesh rendering, direct sensory input processing, autonomous path planning, and unified dashboard integration remain areas for future development.

## Development Environment

- Windows 11 / Windows Subsystem for Linux (WSL)
- ROS 2 Jazzy
- Gazebo Harmonic (8.15.0)
- Python 3
- Tkinter
- Visual Studio Code
- Git / GitHub Version control

## External Resources
ROS 2 Jazzy	Robotics
Gazebo Harmonic	Physics-based simulation
Python	Autonomous decision-making
C++	Sensory input processing
rclpy	Python ROS 2 client library
rclcpp	C++ ROS 2 client library
ros_gz_bridge	ROS 2–Gazebo interoperability
SDF	Physical and environmental modeling
Tkinter	Real-time behavioral visualization
Colcon	ROS 2 package build and integration
Mermaid	UML modeling and documentation
- ROS 2 Jazzy
- Gazebo Harmonic
- Gazebo Fuel
- gazebo_autonomous_driving — Lucas Mazzetto
- Autonomous Vehicle Path Planning — David010
External software packages and assets will be documented alongside their respective implementations and licensing requirements.