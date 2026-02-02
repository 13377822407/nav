cmake_minimum_required(VERSION 3.5)
project(nav2_robot_description)
find_package(ament_cmake REQUIRED)
find_package(xacro REQUIRED)

install(DIRECTORY urdf launch
  DESTINATION share/${PROJECT_NAME}/)

ament_package()
