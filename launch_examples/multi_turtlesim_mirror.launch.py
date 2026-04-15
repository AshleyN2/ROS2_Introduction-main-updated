# example ot launch turtlesim with a turtle and the teleop node to controll the turtle with a keyboard
from launch.actions import DeclareLaunchArgument
from launch.substitutions import TextSubstitution

from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration

from launch import LaunchDescription


def generate_launch_description():
    
    #########################################################################
    # args that can be set from the command line or a default will be used
    background_r_launch_arg = DeclareLaunchArgument(
        "background_r", default_value=TextSubstitution(text="0"),
        description='Red value of the background color.'
    )
    background_g_launch_arg = DeclareLaunchArgument(
        "background_g", default_value=TextSubstitution(text="255"),
        description='Green value of the background color.'
    )
    background_b_launch_arg = DeclareLaunchArgument(
        "background_b", default_value=TextSubstitution(text="0"),
        description='Blue value of the background color.'
    )
    turtle1_ns_launch_arg = DeclareLaunchArgument(
        "turtle1_ns", default_value=TextSubstitution(text="helga"),
        description='Namespace of the default turtle.'
    )
    turtle2_ns_launch_arg = DeclareLaunchArgument(
        "turtle2_ns", default_value=TextSubstitution(text="hans"),
        description='Namespace of the default turtle.'
    )

    #########################################################################
    # Nodes

    # start turtlesim_node in the turtle1 namespace
    # and use args to set parameters
    turtlesim_node = Node(
            package='turtlesim',
            namespace=LaunchConfiguration('turtle1_ns'),
            executable='turtlesim_node',
            name='turtle_sim',
            parameters=[{
                "background_r": LaunchConfiguration('background_r'),
                "background_g": LaunchConfiguration('background_g'),
                "background_b": LaunchConfiguration('background_b'),
            }]
        )

    # a second turtlesim_node in the turtle2 namespace
    # and use args to set parameters
    turtlesim_node2 = Node(
            package='turtlesim',
            namespace=LaunchConfiguration('turtle2_ns'),
            executable='turtlesim_node',
            name='turtle_sim'
        )

    # perform remap so both turtles listen to the same command topic
    forward_turtlesim_commands_to_second_turtlesim_node = Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', [LaunchConfiguration('turtle1_ns'),'/turtle1/pose']),
                ('/output/cmd_vel', [LaunchConfiguration('turtle2_ns'),'/turtle1/cmd_vel']),
            ]
        )

    return LaunchDescription([
        background_r_launch_arg,
        background_g_launch_arg,
        background_b_launch_arg,
        turtle1_ns_launch_arg,
        turtle2_ns_launch_arg,
        turtlesim_node,
        turtlesim_node2,
        forward_turtlesim_commands_to_second_turtlesim_node
    ])