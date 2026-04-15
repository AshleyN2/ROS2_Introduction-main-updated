#include "vel_publisher/vel_publisher.hpp"

#include <math.h>


VelPublisher::VelPublisher() : Node("circle_vel_publisher")
{
    // init. class attributes
    max_lateral_ = 1;
    lateral_freq_ = 10;
    x_vel_ = max_lateral_;

    max_angular_ = 1;
    angular_freq_ = 10;
    yaw_vel_ = max_angular_;

    // Declare and acquire `rate` and `target_turtle` parameter
    rate_ = this->declare_parameter<double>("rate", 10);
    std::string target = this->declare_parameter<std::string>("target_turtle", "turtle1/");

    publisher_ = this->create_publisher<geometry_msgs::msg::Twist>(target+"cmd_vel", 10);

    timer_ = this->create_wall_timer(
        std::chrono::duration<double>(1/rate_), 
        std::bind(&VelPublisher::cmd_callback, this)
    );

    count_ = 0;
}

VelPublisher::~VelPublisher()
{
  RCLCPP_INFO(get_logger(), "Shutting down VelPublisher");
}
   
void VelPublisher::cmd_callback()
{
    rclcpp::Time now = this->get_clock()->now();
    double x = (now.seconds() + now.nanoseconds()/1e9);

    // calculate the new velocities for a circular movement
    if( count_ % int(2*PI*rate_) == 0) {
        x_vel_ = x_vel_ * (-1); // max_angular_*sin(x * PI);
        yaw_vel_ = yaw_vel_ * (-1);
        count_ = 0;
    }

    auto message = geometry_msgs::msg::Twist();
    message.linear.x = x_vel_;
    message.angular.z = yaw_vel_;
    RCLCPP_INFO(this->get_logger(), "Publishing (t: '%f'): linear velocity of '%f' and angular velocity of '%f'", x, message.linear.x, message.angular.z);
    publisher_->publish(message);

    count_++;
}

