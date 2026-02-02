# nav2_robot_description (ROS2 Foxy)

- 功能：提供简单差速底盘 + LiDAR 链接的 URDF/xacro，配套 robot_state_publisher 启动，便于在 RViz 校验 TF。
- 运行：
  ```bash
  ros2 launch nav2_robot_description description.launch.py
  ```
- 可视化：RViz2 选择 Fixed Frame=base_link，添加 TF、RobotModel。
- 后续：可扩展轮子/IMU/相机，作为 Nav2/Cartographer 输入的 TF 基础。
