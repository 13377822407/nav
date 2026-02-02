# nav2_slam_cartographer (ROS2 Foxy)

- 功能：使用 Cartographer 2D 进行 SLAM，输入 /scan + TF(map/odom/base_link)。
- 运行：
  ```bash
  ros2 launch nav2_slam_cartographer cartographer.launch.py
  ```
- 配置：config/cartographer.lua 已设置 map/odom/base_link，use_odometry=true；若无里程计可设 false。
- 输出：/map (OccupancyGrid)，/tf map->odom 由 Cartographer 发布。
- 调试：rviz2 选择 Fixed Frame=map，添加 Map、TF、LaserScan。
