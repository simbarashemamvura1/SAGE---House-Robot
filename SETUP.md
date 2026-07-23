x# SAGE Development Environment Setup

## Prerequisites
- Windows 10/11 with WSL2
- Ubuntu 22.04 (Jammy) running under WSL2

## Installed Stack
- ROS2 Humble Desktop
- Gazebo Classic 11 (via `ros-humble-gazebo-ros-pkgs`)
- Nav2 (`ros-humble-navigation2`, `ros-humble-nav2-bringup`)
- SLAM Toolbox (`ros-humble-slam-toolbox`)
- TurtleBot3 packages (using `waffle_pi` model for camera support)

## Setup Steps
1. Install WSL2 + Ubuntu 22.04: `wsl --install -d Ubuntu-22.04`
2. Update system: `sudo apt update && sudo apt upgrade -y`
3. Install ROS2 Humble following the official ROS2 apt install instructions
4. Install colcon + rosdep, initialize rosdep
5. Source ROS2 in `.bashrc`: `source /opt/ros/humble/setup.bash`
6. Install Gazebo ROS2 integration: `ros-humble-gazebo-ros-pkgs`
7. Install Nav2, SLAM Toolbox, and TurtleBot3 packages
8. Set robot model: `export TURTLEBOT3_MODEL=waffle_pi`

## Verification
- `ros2 run demo_nodes_cpp talker` / `listener` — confirms ROS2 node communication
- `ros2 launch gazebo_ros gazebo.launch.py` — confirms Gazebo-ROS2 bridge (`/clock` topic)
- `ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py` — confirms full sim stack

