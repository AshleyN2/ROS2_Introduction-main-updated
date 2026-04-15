from launch.actions import DeclareLaunchArgument
from launch.substitutions import TextSubstitution

from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration

from launch import LaunchDescription


def generate_launch_description():
    
    #########################################################################
    # args that can be set from the command line or a default will be used
    turtle_ns_launch_arg = DeclareLaunchArgument(
        "turtle_ns", default_value=TextSubstitution(text="helga"),
        description='Namespace of the default turtle.'
    )

    rate_launch_arg = DeclareLaunchArgument(
        "rate", default_value=TextSubstitution(text="1.0"),
        description='Publish rate of the velocity commands.'
    )
    
    #########################################################################
    # Nodes

    turtlesim_node = Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtle_sim',
            namespace=LaunchConfiguration('turtle_ns'),
        )

    pub_example_node = Node(
            package='circle_vel_publisher',
            executable='circle_vel_publisher',
            name='pub_cmd_vel_turtle',
            namespace=LaunchConfiguration('turtle_ns'),
            parameters=[{
                "rate": LaunchConfiguration('rate'),
            }]
        )

    return LaunchDescription([
        turtle_ns_launch_arg,
        rate_launch_arg,
        turtlesim_node,
        pub_example_node,
    ])