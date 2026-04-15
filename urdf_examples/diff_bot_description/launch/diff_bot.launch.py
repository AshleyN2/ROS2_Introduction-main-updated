from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import TextSubstitution, PathJoinSubstitution, LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    ld = LaunchDescription()
    use_sim_time = True

    ########################################################################
    # Constants
    
    description_path = PathJoinSubstitution(
        [FindPackageShare('diff_bot_description'), 'urdf', 'diff_bot.urdf.xacro']
    )
    ########################################################################
    # args that can be set from the command line or a default will be used

    simtime_launch_arg = DeclareLaunchArgument(
        'use_sim_time', 
        default_value='false', choices=['true', 'false'],
        description='If simulation time is used or not.'
    )
    
    namespace_launch_arg = DeclareLaunchArgument(
        'rnamespace', default_value=TextSubstitution(text="robot1"),
        description='Namespace of the robot.'
    )

    rob_descrip_launch_arg = DeclareLaunchArgument(
        'robot_description', default_value=description_path,
        description='Full path to the robot model description.'
    )

    ld.add_action(rob_descrip_launch_arg)
    ld.add_action(rob_descrip_launch_arg)
    ld.add_action(simtime_launch_arg)
    ld.add_action(namespace_launch_arg)
    ########################################################################
    # Nodes

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        namespace=LaunchConfiguration('rnamespace'),
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')},
            {'robot_description': ParameterValue(Command(['xacro', ' ', LaunchConfiguration('robot_description')]), value_type=str)},
            {'frame_prefix': ParameterValue(['/',LaunchConfiguration('rnamespace'),'/'], value_type=str)},
        ],
        # arguments=[description_path], # deprecated
    )

    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        namespace=LaunchConfiguration('rnamespace'),
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')},
            {'robot_description': ParameterValue(Command(['xacro', ' ', LaunchConfiguration('robot_description')]), value_type=str)},
            {'frame_prefix': ParameterValue(['/',LaunchConfiguration('rnamespace'),'/'], value_type=str)},
        ],
    )

    ld.add_action(robot_state_publisher)
    ld.add_action(joint_state_publisher_gui_node)

    return ld
