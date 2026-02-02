cmake_minimum_required(VERSION 3.5)
project(nav2_slam_cartographer)
find_package(ament_cmake REQUIRED)
install(DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}/)
ament_package()
