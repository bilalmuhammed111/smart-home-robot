# Smart Home Robot

A home-assistant robot concept project containing an interactive 3D rover demo and a ROS 2 robot description with STL meshes.

## Project contents

- `Home Assistant Robot in 3D.html` — interactive browser-based 3D concept. Drag to rotate and scroll or pinch to zoom. It loads Three.js from a CDN, so an internet connection is needed.
- `home_robot_description/` — ROS 2 `ament_cmake` package with the robot URDF and its mesh assets.
- `AI Home Assistant Robot Infographic.png`, `Friendly Futuristic Robot Rover.png` — concept artwork.
- `Screenshot 2026-12-29 144853.png`, `Screenshot 2026-12-29 144923.png`, `Screenshot 2026-12-29 144954.png` — project screenshots.
- `Home Assistant Robot in 3D.md` and `claude pdf 1.pdf` — accompanying project notes and reference material.

## View the 3D concept

Open `Home Assistant Robot in 3D.html` in a modern web browser. The demo uses Three.js from cdnjs.

## Build the ROS 2 description package

With ROS 2 and `colcon` installed and sourced, run these commands from the project root:

```bash
colcon build --packages-select home_robot_description
source install/setup.bash
```

The package installs `urdf/` and `meshes/` under the package share directory. The URDF can be found at `home_robot_description/urdf/home_robot.urdf`.

## Scope

This repository contains a robot model and concept materials. It does not currently include robot control software, sensor integrations, or a launch file.

## License

No license has been specified yet. Unless a license is added, standard copyright applies and reuse is not granted by this repository.
