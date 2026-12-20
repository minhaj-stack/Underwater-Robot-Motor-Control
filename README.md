Underwater Robot Motor Control Simulation using ROS 2

This project implements a basic underwater robot motor-control firmware simulator using ROS 2 and Python.
It receives velocity commands through the /cmd_vel topic, calculates corresponding motor RPM values, simulates motor response, and publishes motor telemetry through ROS 2 topics.

Features
* Keyboard-based robot movement control.
* ROS 2 velocity command communication.
* Motor RPM calculation.
* Six-motor response simulation.
* Real-time RPM telemetry publishing.
* Forward, backward, left, right, up and down movement commands.
* Stop functionality.

Technologies Used
* ROS 2
* Python 3
* Ubuntu Linux
* geometry_msgs
* std_msgs

ROS 2 Topics and purposes
/cmd_vel	Velocity command input
/motor_rpm	Motor RPM telemetry output

Installation
Clone the repository:
git clone https://github.com/minhaj-stack/Underwater-Robot-Motor-Control.git

Build the ROS 2 workspace:
cd ~/underwater_robot_ws
colcon build --packages-select motor_control_sim
source install/setup.bash

Running the Project
Terminal 1:
ros2 run motor_control_sim motor_controller

Terminal 2:
ros2 run motor_control_sim keyboard_control

Terminal 3:
ros2 topic echo /motor_rpm

Testing
The keyboard commands and motor RPM telemetry were tested using ROS 2 terminals.

Project Objective
To demonstrate basic underwater robot motor-control logic, velocity command processing, simulated motor response and ROS 2 telemetry communication.

Author

Minhaj Muhammed
