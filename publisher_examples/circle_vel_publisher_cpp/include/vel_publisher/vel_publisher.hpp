#ifndef __VEL_PUBLISHER_HPP
#define __VEL_PUBLISHER_HPP

#include <string> // String functions
#include <chrono> // time functions

#include "rclcpp/rclcpp.hpp" // ROS2 Client Library for C++
#include "geometry_msgs/msg/twist.hpp" // Built-in message type Twist

const double PI = 3.141592653589793238463;

class VelPublisher : public rclcpp::Node
{

  private:
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr publisher_;
    double rate_; // rate in Hz

    double max_lateral_; // maximal lateral velocity in m/s
    double lateral_freq_; // frequenz for the lateral velocity calc. in Hz
    double x_vel_; // lateral velocity in m/s

    double max_angular_; // maximal angular velocity in grad/s
    double angular_freq_; // frequenz for the angular velocity calc. in Hz
    double yaw_vel_; // angular velocity in m/s

    size_t count_; // counter for some operations
     
    void cmd_callback(); // callback function for the publisher

  public:
    VelPublisher();
    ~VelPublisher();
};


#endif /* __VEL_PUBLISHER_HPP */