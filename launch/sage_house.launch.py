import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    pkg_turtlebot3_gazebo = get_package_share_directory('turtlebot3_gazebo')

    world_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'worlds', 'sage_house.world'
    )

    sdf_path = os.path.join(
        pkg_turtlebot3_gazebo, 'models', 'turtlebot3_waffle_pi', 'model.sdf'
    )

    urdf_path = os.path.join(
        pkg_turtlebot3_gazebo, 'urdf', 'turtlebot3_waffle_pi.urdf'
    )
    with open(urdf_path, 'r') as f:
        robot_desc = f.read()

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': world_path}.items()
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'turtlebot3_waffle_pi',
            '-file', sdf_path,
            '-x', '2.5', '-y', '2.5', '-z', '0.05'
        ],
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn_robot
    ])
