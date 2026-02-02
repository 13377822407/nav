# ROS2 自主导航项目（单模块开发与测试拆解方案）

面向目标
- 按阶段化路线（基础→建模→传感→SLAM→Nav2→高级避障→任务调度）单模块开发与验证。
- 每个模块可独立编译/运行/测试，最后在集成环境下组合。
- **已确认环境：ROS2 Foxy**。下面的模块和插件均选择 Foxy 可用且稳定的版本。

技术选型确认（Foxy 兼容）
- 机器人描述/TF：URDF + xacro，robot_state_publisher；TF 树 map→odom→base_link→sensors。
- 传感器：2D LiDAR（sensor_msgs/LaserScan），可扩展深度相机（image + depth_image_proc）。
- SLAM：cartographer_ros（2D）；Foxy 已有二进制包，使用 Lua 配置。
- 定位：AMCL（在线定位）；位姿融合用 robot_localization EKF（Foxy 有）。
- 导航：Nav2（Foxy 默认 NavFn 全局 + DWB 局部）。说明：Smac Planner 在 Galactic 才默认提供，Foxy 请选择 NavFn；TEB 可后期替换，但默认使用 DWB 保持稳定。
- 行为层：BehaviorTree.CPP v3（Nav2 Foxy 依赖）。
- 仿真：Gazebo Classic + RViz2（Foxy 默认），Ignition 需额外安装。
- 可视化/调试：RViz2、rqt_tf_tree、ros2 topic hz/echo、tf2_tools、Foxglove（可选）。

目录建议（单独模块便于并行开发）
- src/robot_description/       # URDF/xacro + meshes + TF launch
- src/sensors/                 # 传感器接入、过滤、录包
- src/slam_cartographer/       # Cartographer 配置与 launch
- src/localization/            # EKF（robot_localization）、AMCL 配置
- src/nav2_bringup/            # Nav2 配置、成本地图、planner/controller 调参
- src/perception_layers/       # 自定义 costmap layer（动态障碍、语义）
- src/task_manager/            # 行为树/状态机，送货/多点任务
- sim/                         # Gazebo worlds、机器人模型、传感器插件
- bags/                        # 录制/回放数据集
- docs/                        # 设计文档、调试手册、调参记录

单模块开发与测试拆解
1) 基础控制/模型验证（Stage1-2）
- 内容：底盘 /cmd_vel → 里程计闭环；URDF + TF；RViz 验证姿态。
- 测试：ros2 topic pub /cmd_vel；rviz2 查看 TF。

2) 传感器集成（Stage3）
- 内容：LiDAR 驱动（或仿真），/scan 时序与 TF 对齐；滤波（简单下采样）。
- 测试：ros2 topic hz /scan；rviz2 显示 LaserScan；tf2_tools view_frames。

3) SLAM（Stage4：Cartographer）
- 内容：cartographer_ros 配置（lua）；/scan + /tf；闭环建图。
- 测试：ros2 launch cartographer_ros ...；rviz2 Map + Trajectory；保存 map。

4) 定位（Stage5：AMCL/EKF）
- 内容：AMCL 配置；或 EKF 融合里程计+IMU；发布 /tf map→odom。
- 测试：手动重定位、rviz2 粒子云；/tf 连续性；/odometry/filtered 质量。

5) 导航核心（Stage5-6：Nav2）
- 内容：Nav2 bringup；全局 Smac、局部 DWB；costmap 层配置（静态图、障碍层、膨胀层）。
- 测试：ros2 action send_goal /navigate_to_pose ...；rviz2 路径/footprint；/cmd_vel 平滑性。

6) 高级功能（Stage6：动态避障/路径优化）
- 内容：自定义 costmap layer（动态障碍），或 TEB 替代 DWB；速度约束/机器人 footprint 精调。
- 测试：动态障碍场景（仿真移动方块）；观察重规划、速度曲线。

7) 任务调度（Stage7：多点/送货 BT）
- 内容：BehaviorTree.CPP，装载/投递/等待等节点；失败重试与超时。
- 测试：多目标队列；异常（目标不可达）处理；回充点任务。

环境与构建
- 工作流：colcon build --symlink-install；每模块独立包，避免全量重编。
- 依赖：rosdep install --from-paths src -i；Nav2/Cartographer/EKF 在 Jazzy 已提供。
- 仿真时间：use_sim_time 统一控制；确保 /clock 发布者存在（Gazebo/cartographer）或设为 false。

调试与常见坑
- TF 不一致：Fixed Frame 与地图 frame 对齐；检查 map→odom→base_link 是否连续。
- QoS 不匹配：/scan 常用 SensorDataQoS；/map 静态可用 transient_local。
- 时间同步：仿真必须 set use_sim_time；bag 回放也同理。
- 地图偏移/扭曲：位姿来源不稳，先用 EKF 融合再做 SLAM/AMCL。
- Nav2 无路径：检查 costmap 是否把起/终点判为障碍；footprint 尺寸合理。
- 动态重规划过慢：降低成本地图更新周期或减小分辨率；调小 inflation 半径。

建议的起步顺序（可并行）
1) 在 sim/ 里准备一个小场景 + 2D LiDAR 机器人；验证 URDF/TF。
2) 跑 Cartographer 建图，输出 PGM+YAML；再切 AMCL + Nav2 导航。
3) 播放 rosbag（含 /scan+/tf）做离线 SLAM/EKF 回放，方便调参。
4) 编写简易 BT：依次导航多目标，确认 Nav2 稳定后再加异常分支。

下一步执行计划（Foxy）
- 第一步：创建基础描述包 `nav2_robot_description`（xacro + robot_state_publisher + TF）并提供 RViz 校验 launch。
- 第二步：创建 `nav2_slam_cartographer` 包，含 cartographer Lua + launch，使用 `/scan` + TF，输出地图。
- 第三步：创建 `nav2_localization` 包，含 AMCL + EKF（robot_localization）配置，加载 Stage6/Cartographer 的地图。
- 第四步：创建 `nav2_bringup` 包，提供 Nav2 Foxy 版参数（NavFn + DWB + costmap），以及 bringup launch。
- 第五步：创建 `nav2_task_manager` 包，提供简单 BT（多点导航队列）。
- 每一步都提供 README（入门友好、调试步骤、常见坑）。

若需要，我可以按上述目录创建空包骨架，并为首个模块（如 Nav2 bringup 或 Cartographer）补全示例 launch 与配置文件，便于直接构建运行。
