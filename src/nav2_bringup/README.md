# nav2_bringup_foxy_minimal

- 功能：提供 Foxy 兼容的 Nav2 最小化启动（NavFn 全局 + DWB 局部）。
- 使用：
  ```bash
  export MAP_YAML=/path/to/map.yaml
  ros2 launch nav2_bringup_foxy_minimal nav2_minimal.launch.py
  ```
- 依赖：map_server 加载已有地图；/tf 应提供 map->odom->base_link；/cmd_vel 由控制器输出；传感器障碍层需在 Nav2 默认 costmap 内配置（可进一步补充）。
- 调试：rviz2 选择 nav2 的默认 config 或手动添加 Map/TF/Path/Marker。
- 参数要点（见 config/nav2_params.yaml）：
  - Planner: NavFn（allow_unknown=true，可穿越未知区域需谨慎）。
  - Controller: DWB，已设置基础速度/加速度、采样数、critic 权重。
  - Costmap: 全局/局部都启用障碍层 + 膨胀层，robot_radius=0.2；障碍层订阅 /scan，max_range 约 10-12m。
  - AMCL: 已给基本粒子/雷达参数，可按实际雷达范围调整。
