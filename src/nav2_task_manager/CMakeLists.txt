cmake_minimum_required(VERSION 3.5)
project(nav2_task_manager)
find_package(ament_cmake REQUIRED)
install(DIRECTORY launch behavior_trees
  DESTINATION share/${PROJECT_NAME}/)

install(PROGRAMS scripts/waypoint_client.py
  DESTINATION lib/${PROJECT_NAME})
ament_package()
