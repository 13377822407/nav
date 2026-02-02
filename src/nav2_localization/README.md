# nav2_localization (ROS2 Foxy)

- 功能：AMCL + robot_localization EKF，提供 map->odom TF 与滤波里程计。
- 运行：
  ```bash
  export MAP_YAML=/path/to/map.yaml
  ros2 launch nav2_localization localization.launch.py
  ```
- 话题：输入 /scan（AMCL）、/odom（EKF）、/imu（EKF，可选）。
- 框架：Foxy 默认 AMCL 与 EKF 都有二进制包，无需源码编译。
- 调试：rviz2 观察粒子云（AMCL）、TF 连续性、/odometry/filtered 平滑性。
