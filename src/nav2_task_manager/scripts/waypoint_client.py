#!/usr/bin/env python3
import math
import sys
from typing import List

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Quaternion
from nav2_msgs.action import NavigateThroughPoses


def yaw_to_quat(yaw: float) -> Quaternion:
    q = Quaternion()
    q.z = math.sin(yaw / 2.0)
    q.w = math.cos(yaw / 2.0)
    return q


class WaypointClient(Node):
    def __init__(self):
        super().__init__('waypoint_client')
        # 通过字符串传参："x1,y1,yaw1;x2,y2,yaw2"（单位: 米, 弧度）
        default_wp = "0,0,0;1,0,0;1,1,0;0,1,0"
        self.declare_parameter('waypoints_str', default_wp)
        wp_str = self.get_parameter('waypoints_str').get_parameter_value().string_value
        self.waypoints = self._parse_waypoints_str(wp_str)

        self.client = ActionClient(self, NavigateThroughPoses, 'navigate_through_poses')
        self.get_logger().info('Waiting for navigate_through_poses action server...')
        self.client.wait_for_server()
        self.get_logger().info(f'Connected. Sending {len(self.waypoints)} waypoints')
        self.send_goal(self.waypoints)

    def _parse_waypoints_str(self, s: str) -> List[List[float]]:
        waypoints = []
        for part in s.split(';'):
            if not part.strip():
                continue
            nums = [float(x) for x in part.split(',')]
            if len(nums) != 3:
                raise ValueError('each waypoint must be x,y,yaw')
            waypoints.append(nums)
        return waypoints

    def send_goal(self, waypoints: List[List[float]]):
        goal_msg = NavigateThroughPoses.Goal()
        for x, y, yaw in waypoints:
            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.pose.position.x = x
            pose.pose.position.y = y
            pose.pose.orientation = yaw_to_quat(yaw)
            goal_msg.poses.append(pose)
        self.get_logger().info('Sending goal path...')
        send_future = self.client.send_goal_async(goal_msg)
        send_future.add_done_callback(self._goal_response_callback)

    def _goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            rclpy.shutdown()
            return
        self.get_logger().info('Goal accepted')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._result_callback)

    def _result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.result}')
        rclpy.shutdown()


def main(argv=None):
    rclpy.init(args=argv)
    try:
        node = WaypointClient()
        rclpy.spin(node)
    except Exception as e:
        print(f'Exception in waypoint client: {e}', file=sys.stderr)
        rclpy.shutdown()
        sys.exit(1)


if __name__ == '__main__':
    main()
