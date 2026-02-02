# nav2_task_manager (Foxy skeleton)

- 目标：基于 BehaviorTree.CPP 管理多目标送货/巡检任务。
- 已提供：
  - BT 树 `behavior_trees/multi_goal_queue.xml`，使用 NavigateThroughPoses，失败尝试清图一次。
  - 简易航点客户端 `scripts/waypoint_client.py`（action: navigate_through_poses），可通过 `waypoints_str` 参数传入路径。
- 启动航点客户端示例：
  ```bash
  ros2 launch nav2_task_manager waypoint_client.launch.py \
    waypoints_str:="0,0,0;1,0,0;1,1,0;0,1,0"
  ```
  前提：Nav2 已 bringup，话题 `navigate_through_poses` 可用，地图/TF 就绪。
- 计划：
  1) 增加 BT：超时/失败重试/返回充电桩分支。
  2) 增加调度 API（REST/gRPC）入口。
