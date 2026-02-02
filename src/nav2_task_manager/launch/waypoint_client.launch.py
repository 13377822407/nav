from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='nav2_task_manager',
            executable='waypoint_client.py',
            name='waypoint_client',
            output='screen',
            parameters=[{'waypoints_str': '0,0,0;1,0,0;1,1,0;0,1,0'}]
        )
    ])
