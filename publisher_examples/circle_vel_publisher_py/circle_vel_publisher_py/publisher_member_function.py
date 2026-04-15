import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from geometry_msgs.msg import Twist


class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.declare_parameter('turtle_name', 'turtle1')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.publisher_cmd_ = self.create_publisher(Twist, 
                                                    f'{self.get_parameter("turtle_name").get_value()}/cmd_vel', 
                                                    10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')
        self.i += 1

        turtle_name = self.get_parameter('turtle_name').get_parameter_value().string_value
        self.get_logger().info(f'Publishing velocity command for {turtle_name}')

        twist_msg = Twist()
        twist_msg.linear.x = 0.5
        twist_msg.angular.z = 0.5
        self.publisher_cmd_.publish(twist_msg)



def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()