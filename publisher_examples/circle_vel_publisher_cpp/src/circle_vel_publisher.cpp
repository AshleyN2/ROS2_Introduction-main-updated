#include "rclcpp/rclcpp.hpp" // ROS2 Client Library for C++

#include "vel_publisher/vel_publisher.hpp"

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<VelPublisher>());
  rclcpp::shutdown();
  return 0;
}