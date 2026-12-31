# Smart Home Robot

A home-assistant rover concept and ROS 2 robot description, with launch configurations for RViz2 and Gazebo Fortress.

## Repository layout

- `home_robot_description/` — ROS 2 package: URDF, STL meshes, RViz configuration, launch files, and a Gazebo world.
- `assets/images/` — concept artwork and screenshots.
- `demos/web/` — interactive browser-based 3D concept.
- `docs/` — design notes and reference material.

## Requirements

The simulation setup targets **ROS 2 Humble and Gazebo Fortress**. Install ROS 2 `colcon` and the following ROS packages in a sourced ROS environment:

```bash
sudo apt install python3-colcon-common-extensions \
  ros-humble-robot-state-publisher \
  ros-humble-joint-state-publisher-gui ros-humble-rviz2 \
  ros-humble-ros-gz-sim ros-humble-ros-gz-bridge \
  ros-humble-geometry-msgs ros-humble-nav-msgs \
  ros-humble-sensor-msgs ros-humble-rosgraph-msgs ros-humble-tf2-msgs
```

## Build

From the repository root in a ROS 2 Humble environment:

```bash
colcon build --symlink-install --packages-select home_robot_description
source install/setup.bash
```

## Visualize in RViz2

```bash
ros2 launch home_robot_description display.launch.py
```

The launch file starts `robot_state_publisher`, joint sliders, and RViz2 with the included display configuration. Move the sliders to inspect the head and arm joints.

## Simulate in Gazebo Fortress

```bash
ros2 launch home_robot_description gazebo.launch.py
```

The launch file starts the included test world, spawns the robot, and bridges the simulation clock, odometry, and velocity command. Drive the four-wheel base by publishing a `geometry_msgs/msg/Twist` to `/cmd_vel`; for example:

```bash
ros2 topic pub --rate 5 /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.1}, angular: {z: 0.0}}"
```

Stop the command with `Ctrl+C`. The model uses the Fortress differential-drive system plugin; arm and head joints are modeled in the URDF for visualization.

## Browser demo and project materials

Open [the web demo](demos/web/index.html) in a modern browser. It loads Three.js from a CDN, so an internet connection is required. Artwork and screenshots are in `assets/images/`; design notes and the supplied reference PDF are in `docs/`.

## Scope and license

This repository contains the robot model, visualization/simulation setup, and concept materials. It does not include physical robot drivers, autonomous navigation, or sensor hardware integrations. No reuse license has been granted.
