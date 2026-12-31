import shlex
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    package_share = Path(get_package_share_directory("home_robot_description"))
    ros_gz_share = Path(get_package_share_directory("ros_gz_sim"))
    world = package_share / "worlds" / "home_robot_world.sdf"
    robot_description = (package_share / "urdf" / "home_robot.urdf").read_text(
        encoding="utf-8"
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            str(ros_gz_share / "launch" / "gz_sim.launch.py")
        ),
        launch_arguments={
            "gz_args": f"-r -v 3 {shlex.quote(str(world))}"
        }.items(),
    )

    return LaunchDescription(
        [
            gazebo,
            Node(
                package="robot_state_publisher",
                executable="robot_state_publisher",
                name="robot_state_publisher",
                output="screen",
                parameters=[
                    {"robot_description": robot_description, "use_sim_time": True}
                ],
            ),
            Node(
                package="ros_gz_bridge",
                executable="parameter_bridge",
                name="gazebo_bridge",
                output="screen",
                arguments=[
                    "/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock",
                    "/cmd_vel@geometry_msgs/msg/Twist]ignition.msgs.Twist",
                    "/joint_states@sensor_msgs/msg/JointState[ignition.msgs.Model",
                    "/odom@nav_msgs/msg/Odometry[ignition.msgs.Odometry",
                    "/tf@tf2_msgs/msg/TFMessage[ignition.msgs.Pose_V",
                ],
            ),
            Node(
                package="rviz2",
                executable="rviz2",
                name="rviz2",
                output="screen",
                arguments=[
                    "-d",
                    str(package_share / "config" / "home_robot_gazebo.rviz"),
                ],
                parameters=[{"use_sim_time": True}],
            ),
            Node(
                package="ros_gz_sim",
                executable="create",
                name="spawn_home_robot",
                output="screen",
                arguments=[
                    "-world",
                    "home_robot_world",
                    "-topic",
                    "robot_description",
                    "-name",
                    "home_robot",
                    "-x",
                    "0",
                    "-y",
                    "0",
                    "-z",
                    "0.02",
                ],
            ),
        ]
    )
