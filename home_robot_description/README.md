# `home_robot_description`

ROS 2 `ament_cmake` package for the home assistant rover model and its RViz2 / Gazebo Fortress launch configurations.

## Contents

- `urdf/home_robot.urdf` — robot links, inertial properties, joints, and Fortress drive/state-publisher systems.
- `meshes/` — visual and collision STL assets referenced by the URDF.
- `config/` — RViz2 display presets for standalone and Gazebo use.
- `worlds/home_robot_world.sdf` — basic lit test environment with a ground plane.
- `launch/display.launch.py` — robot state publisher, joint sliders, and RViz2.
- `launch/gazebo.launch.py` — Gazebo Fortress, ROS bridges, model spawning, and RViz2.

## Build and launch

From the ROS 2 Humble workspace root:

```bash
colcon build --symlink-install --packages-select home_robot_description
source install/setup.bash
ros2 launch home_robot_description display.launch.py
```

To run the physics simulation instead:

```bash
ros2 launch home_robot_description gazebo.launch.py
```

The simulation exposes `/cmd_vel`, `/odom`, `/joint_states`, `/clock`, and `/tf`. Send `geometry_msgs/msg/Twist` messages to `/cmd_vel` to drive the base.
