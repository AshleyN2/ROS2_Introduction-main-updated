cmake_minimum_required(VERSION 3.8)
project(circle_vel_publisher)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)

## informations for the library
include_directories(
  include
   ${catkin_INCLUDE_DIRS}
)

add_library(vel_publisher_library SHARED
  src/vel_publisher/vel_publisher.cpp
)
ament_target_dependencies(vel_publisher_library 
  rclcpp 
  geometry_msgs
)

install(TARGETS
  vel_publisher_library
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)

## informations for the executable
# so that the application can be run with "ros2 run"
add_executable(circle_vel_publisher src/circle_vel_publisher.cpp)
target_link_libraries(circle_vel_publisher vel_publisher_library)
ament_target_dependencies(circle_vel_publisher rclcpp geometry_msgs)

target_include_directories(
  ${PROJECT_NAME} 
    PUBLIC
      $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
      $<INSTALL_INTERFACE:include>
)

# so that ros2 run can find the executable
install(TARGETS 
  circle_vel_publisher
  DESTINATION lib/${PROJECT_NAME}
)

# Install launch files.
install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
)

# close the project setup
ament_package()
