import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_share = get_package_share_directory('nav2_slam_cartographer')
    lua = os.path.join(pkg_share, 'config', 'cartographer.lua')
    return LaunchDescription([
        Node(
            package='cartographer_ros',
            executable='cartographer_node',
            name='cartographer_node',
            output='screen',
            arguments=['-configuration_directory', os.path.join(pkg_share, 'config'),
                       '-configuration_basename', 'cartographer.lua']
        ),
        Node(
            package='cartographer_ros',
            executable='cartographer_occupancy_grid_node',
            name='occupancy_grid_node',
            output='screen',
            parameters=[{'resolution': 0.05, 'publish_period_sec': 1.0}]
        )
    ])
