:warning:
The main branch includes the solutions, the student branch is for releases!
:warning:

In this lecture, we give you a brief introduction to ROS 2. Not all aspects are covered, e.g. C++/Python development introduction, but enough to get the picture.

In the lab, we are going to go through the lecture slides and do some exercises. The exercises are discussed in this document (README.md/README.pdf).

:warning:
NOT FOR STUDENTS: the instruction repository is the ROS 2 Intro Lab Server, see https://github.com/IT-U-Teaching/ROS2_Intro-lab-server.
:warning:

You have to fulfil the prerequisites to be able to do the exercises. Before the lab starts, please install them all!

Additionally, you can find a journal article in this folder, which introduces ROS 2 (Robot Operating System 2 - Design, architecture, and uses in the wild.pdf). 

# Prerequisites
For this lecture your host system has to fulfil the following requirements:
- Windows 10/11 (see https://docs.docker.com/desktop/install/windows-install/#system-requirementsv)
- Install XServer Windows VcXsrv - available @ https://sourceforge.net/projects/vcxsrv/
- Install Docker Desktop for Windows, ~2,5 GB - available @ https://www.docker.com/products/docker-desktop/ 
- Free disk space of approx. 2 GB (for the Docker images you are working with)

Recommended as a development tool is Visual Studio Code (VSC, https://code.visualstudio.com/, ~300 MB) with the C/C++ Microsoft extension (~ 0.4 GB),
but any other C++ IDE is okay.

Overall a free disk space of approx. 6GB incl. VSC is necessary.

## Docker Installation
Download the installer for Docker Desktop from [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/) and run the installer.
<br>It is possible that you have to do several steps to be able to use Docker Desktop on your system.
1. A warning occurs after the Docker installation about an incomplete installation of a linux kernel. This warning is easy to solve, just click on the link in the warning, download the update package, execute it, run a PowerShell and execute `wsl --set-default-version 2` . After a restart the warning is gone.
<img src="./images/Warning_after_docker_install.png" alt="drawing" width="350" />

2. If you install Docker with a user, which is not the administrator of your system, your user has to be added to a specific user group, "docker-users".

Open the Computer Management (Computerverwaltung), go to "Users and groups" ("Lokale Benutzer und Gruppen") and open "groups" (Gruppen). You can add your user to the group through the properties windows of the group "docker-users". Here you can see some screenshots of the process steps:
<img src="./images/computermanagement.png" alt="Root CM" width="250" />
<img src="./images/computermanagement_usergroup.png" alt="User Group" width="250" />
<br><img src="./images/computermanagement_usergroup_properties.png" alt="User Group Properties" width="200" />
<img src="./images/computermanagement_add_user.png" alt="Add User" width="200" />

## PowerShell Execution Policy
If the command 
```
Get-ExecutionPolicy -List
```
shows only `Undefined` you have to set a policy to be able to execute scripts.
An unrestricted policy allows to execute scripts but you're prompted for permission before it runs. You can set it for the current user with the command
```
Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope CurrentUser
```
<sup>Source: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy?view=powershell-7.3
# Docker
In this lecture, we provide you with a Dockerfile for your development environment. This adds additional requirements for your system but with the advantages:

- it is a sandbox environment - isolated from your system
- any change in the Docker Container is not permanent (with the given run command)
- you don't need knowledge about the installation of ROS2 and other applications
- you don't need knowledge of Docker
- you only have to use a Microsoft PowerShell and the given PowerShell scripts

If you are interested you can find an intro @ [PickNik: Docker for MoveIt and ROS Tech Talk](https://www.slideshare.net/secret/vdPbBCNB3LamRy).

The directories
- configurations
- launch_examples
- publisher_examples\circle_vel_publisher
- publisher_examples\circle_vel_publisher
- urdf_examples\diff_bot_description
- urdf_examples\diff_arm_description

are directly mounted into the Docker container. That means, that any change is directly seen in the Docker container. Therefore you can work with VSC on the files in those directories on your host and you are not forced to use a text editor in the Docker container. 

Also, you can save files generated in the Docker container (in another directory) to those to be able to access/save them on your Docker host system.

## Side Notes
In this lecture a public Docker image `ros:jazzy-ros-base` is used as a base, which includes the following ROS packages:

| package | description |
|---|---|
| ros-core | The base package to be able to use ROS2 concepts. |
| rosbag2 | A package to be able to record data of a ROS2 network. |
| geometry2 | Enables the Transform Library in ROS2. |
| urdf | Unified Robot Description Format (URDF) package for ROS. |
| kdl_parser | A parser from URDF to kinematic chains, etc. |
| robot_state_publisher | The package takes the joint angles of the robot as input and publishes the 3D poses of the robot links, using a kinematic tree model of the robot. |

This image has a size of ~ 430 MB.
The setup can be looked up @ https://github.com/osrf/docker_images/blob/master/ros/jazzy/ubuntu/focal/ros-core/Dockerfile and https://github.com/osrf/docker_images/blob/master/ros/jazzy/ubuntu/focal/ros-base/Dockerfile.

For this lecture additional packages are installed, e.g. RQt (QT-based GUI), leading to an image size of ~ 1.2 GB. The setup can be seen in the file `Dockerfile`.

# ROS2 Introduction

The introduction to ROS 2 is separated into three blocks. In the first block, you will get familiar with the Command Line Interface (CLI) commands. They can be used to start applications, get information about the system, etc.

The second block covers the development of a simple ROS2 application in C++. ROS2 applications can be implemented in Python, C++ and Java (see rcl interfaces).

The third part covers the representation of a robot model in ROS2.

## Get familiar with CLI
First, start a PowerShell and change the directory to the *ROS2_Intro-lab-server*.
Now you are able to execute `.\build_docker.ps1` to generate the Docker Image on your system. After the process is finished you can start the Docker image and connect to the running Docker Container.
This is done by executing `.\run_docker.ps1`.

Now you should see `root@hal:/#` and you can start with the tutorial.
The shell where you executed `.\run_docker.ps1` is the main shell. That means if you close this shell the container will stop and all other attached shells lose the connection.

In this lecture a specific syntax for commands is used, you can find an introduction for the brackets @ https://developers.google.com/style/code-syntax#best-practices. Additionally, the angled brackets `<` and `>` are used to indicate required arguments - for better readability.

An introduction to the Linux terminal can be found @ https://industrial-training-master.readthedocs.io/en/foxy/_source/prerequisites/The-Linux-Terminal.html.
For more information to CLI commands take a look @ https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools.html and @ the [CLI Cheat Sheet](https://github.com/ubuntu-robotics/ros2_cheats_sheet/blob/master/cli/cli_cheats_sheet.pdf).

Be careful when copying commands from the PDF, sometimes a line break is hidden. You can check by copying the command first into a text file.

### Start an executable
A ROS executable can be started in the CLI with the command
`ros2 run <package name> <executable name> [<argument1> ...]`.
The packages installed in the system can be extracted with the command `ros2 pkg list` and the executables of those with `ros2 pkg executables <package name>`.

The command `ros2 pkg executables turtlesim` should list some executables, e.g. `turtlesim_node`. The list containes the package name and the executable names.

![Console ouput ros2 pkg](./images/ros2_pkg_executables_turtlesim.PNG)

An execution can be stopped/interrupted with `Ctrl`/`Strg + c`.

In this lecture, we are mainly working with the turtle simulation *turtlesim*. The simulation provides a 2D environment and a turtle which can be controlled. The start command is `ros2 run turtlesim turtlesim_node`.
As you can see, after executing the command, the shell is blocked - no further commands can be executed - due to the graphical interface.
Therefore, you have to open another PowerShell and execute the script `.\attach_docker.ps1`. This script contains a Docker command to attach to the running Docker container.

An error which can occur is the "X11 connection broke" - error:

![X11 error](./images/X11_error1.png)

If that happens just restart the application, e.g. turtlesim.

### Node Information
After attaching to the Docker container with the second PowerShell information about the running node can be extracted.
The command `ros2 node list` lists all active nodes. Specific information about a node can be looked up with `ros2 node info <node name>` e.g. `ros2 node info /turtlesim`. 

### Network Information
The command `ros2 { node | topic | service | action } list` lists all active communication possibilities and partners (nodes). The ROS graph - which holds information about the communication channels and nodes - can be displayed with an RQt tool, which can be executed with `rqt_graph`.

A ROS graph of one running executable is not really interesting, therefore execute `ros2 run turtlesim turtle_teleop_key`. Now open a new (third) PowerShell, attach to the container and take a look at the ROS graph again.

### Topics
Not only information about a node can be interesting but also about topics, which can be extracted by `ros2 topic info <topic name> ` e.g. `ros2 topic info /turtle1/cmd_vel`. As you already know, messages send on a topic do have a specific structure. A message type can be extracted by `ros2 interface show <msg type>` e.g. `ros2 interface show geometry_msgs/msg/Twist`.

A topic can be subscribed to in a shell with the command `ros2 topic echo <topic name>` so that the messages sent over the topic are displayed. Try `ros2 topic echo /turtle1/cmd_vel` in the third shell and control the turtle with the keyboard teleoperation in the second shell.

It is also possible to publish messages into a topic from the shell with the command `ros2 topic pub <topic name> <msg type> "<data>"`, which can be helpful to test and debug your application.

Now close the teleoperation in the second shell with `Ctrl + c`/`Strg+c` and execute `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"` and
`ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0}}"`. You should see the exact same values in the third shell.

### + How far is the turtle moving with --once
0.001 * update_timer_->interval() @ https://github.com/ros/ros_tutorials/blob/fe0c36b4b51ad4651364161864a00027d5c5939b/turtlesim/src/turtle_frame.cpp#L268

update_timer_->setInterval(16); @ https://github.com/ros/ros_tutorials/blob/fe0c36b4b51ad4651364161864a00027d5c5939b/turtlesim/src/turtle_frame.cpp#L57

interval holds milliseconds @ https://doc.qt.io/qt-6/qtimer.html

--> `time_interval * vel * scale` 
(default bei turtle_teleop_key: 
time_interval = 16 ms;
vel = 1.0 m/s;
scale = 2.0)
-->Länge 32 mm; Zeit 16 ms

### Services
Information about a service can be extracted with
+ `ros2 service list` - lists all services in the system
+ `ros2 node info <node name>` - lists all services of a node with the service types
+ `ros2 service type <service name>` - lists the service type of a service
+ `ros2 service find <service type>` - lists the services which use the service type
+ `ros2 service call <service name> <service type> [<service data>]` - calls a service

The service to reset the turtle simulation uses a special service type - an empty data field.
Try to reset the simulation with `ros2 service call /reset std_srvs/srv/Empty` and try to
teleport the turtle with
`ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 1.0, y: 1.0, theta: 0.5}"`.

For further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Services/Understanding-ROS2-Services.html#ros2-service-type.

### Actions
Information about an action can be extracted with
+ `ros2 action list [--show-types]` - lists the actions in the systems (with the action type)
+ `ros2 node info <node name>` - lists all action servers and clients of a node incl. the action types
+ `ros2 action info <action name> [--show-types]` - prints how many servers and clients are using this action (with the action type)
+ `ros2 action send_goal <action name> <action type> [-f|--feedback] [<action data>]` - calls an action (incl. feedback)
 
Now try to rotate the turtle in the simulation incl. feedback output:
```
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute {'theta: -1.57'} --feedback
```

For further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Actions/Understanding-ROS2-Actions.html.

### Exercise:
Do these exercises by yourself:

1. Start a turtle simulation in the namespace "helga".
   <br> S: `ros2 run turtlesim turtlesim_node --ros-args -r __ns:=/helga`
2. Publish a string message @ topic "chatting" into the ROS system.
   <br> S: `ros2 topic pub /chatting std_msgs/msg/String "{data: hallo}" -r 10`
3. Display the information of the topic "chatting" in another shell.
   <br> S: `ros2 topic echo /chatting`
4. Move the turtle in the simulation from exercise 1 by publishing into the dedicated "cmd_vel" topic.
   <br> S1: `ros2 topic pub --rate 1 /helga/turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"`
   <br> S2: `ros2 topic pub --once /helga/turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"  ` 
5. Move the turtle to the pose x = 1.5, y = 2.1, theta = 0.5 in the simulation.
   <br> S: `ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute "{x: 1.0, y: 1.0, theta: 0.5}"` 
6. Send a goal to the action server of a turtle to rotate to a specific angle.
   <br> S: `ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}"`
7. Start the RQt with the perspective in the folder "configurations" and make yourself familiar with this tool.
   <br> S: `rqt --perspective-file /catkin_ws/src/praktikum_fleet/configurations/rqt_turtlesim.perspective`

## Launch script
ROS executables can be started - in a bulk - with launch scripts.

For example, it is possible to start two turtle simulations with one "command" by using `ros2 launch <package name> <launch script> [<arg1> ...]`.
Take a look at "launch_examples/multi_turtlesim.launch.py" and try to understand it.

Close all active applications in the container (hit `Crtl+c|Strg+c` in each open shell) and execute the following commands in one shell:
```
cd /launch_examples
ros2 launch multi_turtlesim.launch.py
```
After starting two simulations, try to control a turtle with
<br>`ros2 topic pub -r 10 /helga/turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"`
or 
<br> `ros2 run turtlesim turtle_teleop_key --ros-args -r __ns:=/helga` .

What happened? Is there a problem?

Both turtles behave exactly the same.
It can be a problem if you don't want that.
The source of that behaviour is that both simulations spawn the turtles with an ascending numbering and both simulations are located in the same namespace.
The solution is to use different namespaces. The launch script allows arguments to set the namespace of the simulations, lets's try this:<br> `ros2 launch /launch_examples/multi_turtlesim.launch.py turtle2_ns:=mecha`.

Close the simulation and execute <br> `ros2 launch /launch_examples/multi_turtlesim_mirror.launch.py` . Try to explain the difference (you can use all CLI and GUI tools you know to get information).
Also, take a look @ "launch_examples/multi_turtlesim.launch.py".

For further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Launching-Multiple-Nodes/Launching-Multiple-Nodes.html and https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Launch-Main.html.

## Publisher in C++
Controlling a robot per commands in the shell is cumbersome. If an interface like from the turtle simulation - the topic `cmd_vel` - exists, you can write a custom publisher to perform a task. For example, drive a geometric form e.g. circle in alternating directions (forward, backward). You can find a C++ example in the directory `publisher_examples\circle_vel_publisher_cpp`.
(This lecture does not cover C++/Java.)

Here are the steps necessary to implement the `circle_vel_publisher_cpp`:

The first step is to create the package base with the command `ros2 pkg create <package name> [--dependencies <dep1> ... <depN>]`. The dependencies for this example are the rcl interface for C++ `rclcpp` and the message type `geometry_msgs/msg/Twist` for the `cmd_vel` topic. It is not possible to add a specific message type as a dependency but the message type group, for `geometry_msgs/msg/Twist` it is `geometry_msgs`.

You don't need to know all dependencies at the start of your implementation. They can be added to `package.xml` and `CMakeLists.txt` at any time.
The `package.xml` contains information about the ROS package which is retrieved by the ROS system, and includes information for the build process, the execution process, etc. The `CMakeLists.txt` contains information only for the build and install process.

The command `ros2 pkg create circle_vel_publisher_cpp --dependencies rclcpp geometry_msgs` creates the package base. The output of this command is a summary of information about the create process and completed tasks:
```
going to create a new package
package name: circle_vel_publisher_cpp
destination directory: /helga_ws/scr/
package format: 3
version: 0.0.0
description: TODO: Package description
maintainer: ['root <root@todo.todo>']
licenses: ['TODO: License declaration']
build type: ament_cmake
dependencies: ['rclcpp', 'geometry_msgs']
creating folder ./circle_vel_publisher_cpp
creating ./circle_vel_publisher_cpp/package.xml
creating source and include folder
creating folder ./circle_vel_publisher_cpp/src
creating folder ./circle_vel_publisher_cpp/include/circle_vel_publisher
creating ./circle_vel_publisher_cpp/CMakeLists.txt
```
This package should include a specific launch script, therefore, in the second step, a launch dependency for the execution can be included in `package.xml`. The `depend` elements should be ordered and grouped for readability and transparency. Therefore, the element `<exec_depend>ros2launch</exec_depend>` should be inserted after all other `depend`-groups into `package.xml`. 
The build process does not need information about the launch scripts, but the install process. Therefore, the following lines have to be added to the `CMakeLists.txt`:
```
# Install launch files.
install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
)
```
The difference between `<depend>` and `<exec_depend>` is that the dependencies are necessary for all process steps or just for the execution, respectively.

In the third step, the necessary files for the ROS application should be created. This includes header files ('\*.hpp') for the class declarations, files for the class implementation ('\*.cpp') and files for the executable ('\*.cpp').

The header files are stored in the include folder and the files containing the implementation are stored in the source (src) folder. For example, 'vel_publisher.hpp' into 'include\vel_publisher\', 'vel_publisher.cpp' into 'src\vel_publisher\' and 'circle_vel_publisher.cpp' into 'src\'.

In the build process, the build tools must have all those information. Therefore, additional information has to be placed into `CMakeLists.txt`.
Adding the include directory with
```
include_directories(
  include
   ${catkin_INCLUDE_DIRS}
)
```
and the implementation with
```
add_library(vel_publisher_library SHARED
  src/vel_publisher/vel_publisher.cpp
)
ament_target_dependencies(circle_vel_publisher_cpp 
  rclcpp 
  geometry_msgs
)
```
include the information for the build process.
The information
```
install(TARGETS
  circle_vel_publisher_cpp
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)
```
are added for the install process.
After that, add the executable with the name'circle_vel_publisher_cpp' so you can run your node using `ros2 run`:
```
add_executable(circle_vel_publisher_cpp src/circle_vel_publisher.cpp)
target_link_libraries(circle_vel_publisher_cpp vel_publisher_library)
ament_target_dependencies(circle_vel_publisher_cpp rclcpp geometry_msgs)
```
Finally, add the install(TARGETS…) section so `ros2 run` can find your executable:
```
install(TARGETS
  circle_vel_publisher_cpp
  DESTINATION lib/${PROJECT_NAME})
```
For more information about CMake see https://cmake.org or https://cmake.org/cmake/help/latest/guide/tutorial/index.html.

After the configuration, the class structure can be declared in the header file 'vel_publisher.hpp'.
The class should inherit from the ROS node class so that it is possible to add the class to the executor - which is declared by
```cpp
class VelPublisher : public rclcpp::Node
```
A publisher has to send messages - normally - at a specific rate, which is possible with a timer, which is declared by the private member of the class 
```cpp
rclcpp::TimerBase::SharedPtr timer_;
```
Another private member is the actual publisher
```cpp
rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr publisher_;
```
A publisher does need a callback method, which is covert with
```cpp
void cmd_callback();
```

In the next step, the class should be implemented in 'vel_publisher.cpp' and after that used in the executable 'circle_vel_publisher.cpp'.

For further information about software development with C++ see the recommendation of the ROS-Industrial @ https://industrial-training-master.readthedocs.io/en/foxy/ and https://colcon.readthedocs.io/en/released/.
Programming a publisher is also possible in another language e.g. in Python, for further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html.

### Build Tool
In the ROS ecosystem different build tools are available, but recommended is `colcon`.
To build a ROS package you have to change to your workspace which contains the application (in the source directory) and execute for one specific package the command
`colcon build --packages-select <name-of-pkg>` e.g. `colcon build --packages-select circle_vel_publisher`
or for all packages in the workspace use
`colcon build`.

For further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Colcon-Tutorial.html.

## Publisher in Python

See https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html

### Build Tool
In the ROS ecosystem different build tools are available, but recommended is `colcon`.
To build a ROS package you have to change to your workspace which contains the application (in the source directory) and execute for one specific package the command
`colcon build --packages-select <name-of-pkg>` e.g. `colcon build --packages-select circle_vel_publisher`
or for all packages in the workspace use
`colcon build`.

For further information see https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Colcon-Tutorial.html.

### Start the publisher
After a build, the workspace has to be sourced by executing `. install/setup.bash`.
Now it is possible to run the publisher with `ros2 launch circle_vel_publisher circle_vel_publisher.launch.py`
or `ros2 launch circle_vel_publisher circle_vel_publisher_turtlesim.launch.py rate:=0.5`.
### Exercise
1. Launch the turtle simulation with a differend background as default.
   <br>S: `ros2 launch /launch_examples/turtlesim_teleop.launch.py background_r:=255`
2. Write a publisher for the turtle topic `\cmd_vel` to drive a Lissajous-Figur or a geometric figure except a circle. The package base is already available in the folder 'publisher_examples/figure_vel_publisher'. You only have to fill the function body of the callback function. Additional, the `CMakeLists.txt` has to be extended and the launch script must be written.
3. Write a launch script which starts the turtle simulation and your publisher node.

# Build a robot model
Normally, a robot is designed in a CAD application, among other things, from which the meshes are generated. In this lecture, we build a small, simple mobile platform with a differential drive without any fancy look - no meshes. 

Here are the steps necessary to build that robot (see folder `urdf_examples\diff_bot_description`):

First, a ROS package is created for the robot description
`ros2 pkg create diff_bot_description --dependencies urdf xacro robot_state_publisher` 
The include and source folder can be replaced with an urdf, a mesh, a launch, a params and a config folder.

The `CMakelist.txt` must be extended with
```
install(DIRECTORY
  launch urdf params
  DESTINATION share/${PROJECT_NAME}/
)
```
so that all necessary folders to bringup the robot model are accessible.

The robot should consist of a body, two wheels and a ball caster.
A macro for the wheels is useful, but for other elements of the mobile robot, it would be excessive. For readability and modularity, the macros are separated from the main robot model.

All files have to start with an XML declaration and a body element `<robot>`:
```xml
   <?xml version="1.0"?>
   <robot xmlns:xacro="http://www.ros.org/wiki/xacro">

   </robot>
```

Colours must be defined by ourselves, therefore, create a file for colours, e.g. `colours.urdf.xacro`, in the urdf directory. This file is our source for all used colours. A colour is a material element, e.g.
```xml
    <material name="black">
        <color rgba="0 0 0 1"/>
    </material>
```
and is represented by four floats: red, green, blue, and gamma.
The conversion from rgb-integer (0-255) to the float value is simple: $integer\, value / 255$.

Create a `diff_bot.urdf.xacro` and add the colour macro as the first element, as follows
```xml
   <xacro:include filename="colours.urdf.xacro" />
```
According to the REP 105 a mobile robot has to have a `base_link` frame. In URDF a link represents a frame in ROS 2. Adding
```xml
<link name="base_link" />
```
does the trick.

In the next step, a body is added. The body should look like the iRobot Roomba body. A cylinder with a radius of 16.51 cm, a height of 6.1 cm and a wheel offset of the centre of 3.08 cm. The chassis clearance is 1.5 cm.


### Body
First, define some constants at the top of the file - it is always preferable to set constants in a block at the top of a script/file.
```xml
<xacro:property name="base_height"       value="0.061" />
<xacro:property name="base_radius"       value="0.1651" />
<xacro:property name="wheel_offset"      value="0.0308" /> <!-- thats also the offset for the reference frame "body" -->
<xacro:property name="chassis_clearance" value="0.015" />
```
Those constants can be used to create the body and a suitable body - base link - transform. Constants can be accessed with the brackets: `${<prop. name>}`. Every link represents a local frame and the elements `<visual>..</visual>`, `<collision>..</collision>` and `<inertial>..</inertial>` are located in this local frame at the pose given in `<origin ... />`. In relation to a body the standard is x forward, y left and z up.
```xml
<link name="body_link">
   <visual>
      <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0" />
      <geometry>
         <cylinder length="${base_height}" radius="${base_radius}" />
      </geometry>
      <material name="helga_red" />
   </visual>

   <collision>
      <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0" />
      <geometry>
         <cylinder length="${base_height}" radius="${base_radius}" />
      </geometry>
   </collision>

   <inertial>
      <mass value="5" />
      <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0" />
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.5" />
   </inertial>
</link>
```
A connection between to links is defined with the element `<joint> ... </joint>`.
After the definition of the `body` and the `base_link`, a connection between does is created with the element `<joint>...</joint>`. The sub-element `<origin .../>` of a joint gives the transformation from the parent to the child frame.
```xml
<joint name="body_to_base" type="fixed" >
   <parent link="base_link" />
   <child link="body_link" />
   <origin xyz="${wheel_offset} 0.0 ${base_height/2+chassis_clearance}" rpy="0.0 0.0 0.0" /> <!-- from parent to child -->
</joint>
```
Every time the model is changed, it can be checked with the command `xacro <name>.xacro > [<name>.urdf]` and the build process must be executed:
```
cd /helga_ws
colcon build --packages-select diff_bot_description && . install/setup.bash
```
CLI commands can be concatenated with `&&`.

The frame tree of this small model displayed with `rqt_tf_tree`, looks like this:

<img src="./images/tf_robot_model_body_base.PNG" alt="drawing" width="250" />


Or with RViz (`ros2 run rviz2 rviz2`).
The visual and the frame information can be viewed in RViz2. Everytime RViz2 is executed, it starts with the default configuration - but it is possible to start it with an own configuration, e.g.
`ros2 run rviz2 rviz2 -d src/diff_bot_description/config/rob_model.rviz`

<img src="./images/tf_robot_model_body_base_rviz2.PNG" alt="drawing" width="250" />

The frames are coloured in RViz: x is red, y is green and z is blue.


### Wheels
A macro for the wheels is handy, due to the small difference in placement of the wheels.
First, the file `body_macros.urdf.xacro` has to be created in the urdf directory, with the necessary elements.
A macro consists of a header (`<xacro:marcro name="<name>" [params="..."]`) and a body - filled with different elements, in our case, a link and a joint.

Parameters can be used in macros, which have to be declared in the macro header with the key word `params`. A parameter can be used with `${<parameter>}`. Also, calculations are possible with `${...}` - parameters can be used as well, e.g. `${mass*(3*r*r+h*h)/12}`.
```xml
   <xacro:macro name="default_wheel" params="prefix parent radius tire_width wheel_track wheel_offset mass reflect">
      <link name="${prefix}_wheel">
         <visual>
            <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0"/>
            <geometry>
               <cylinder length="${tire_width}" radius="${radius}"/>
            </geometry>
            <material name="black"/>
         </visual>
         <collision>
            <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0"/>
            <geometry>
               <cylinder length="${tire_width}" radius="${radius}"/> <!-- for gazebo a sphere would have a better suited ground contact -->
            </geometry>
         </collision>
         <inertial>
            <mass value="${mass}" />
            <inertia ixx="${mass*(3*radius*radius+tire_width*tire_width)/12}" ixy="0.0" ixz="0.0"
                     iyy="${mass*(3*radius*radius+tire_width*tire_width)/12}" iyz="0.0"
                     izz="${mass*radius*radius/2}" />
         </inertial>
      </link>

      <joint name="${prefix}_wheel_joint" type="continuous">
         <parent link="${parent}"/>
         <child link="${prefix}_wheel"/>
         <origin xyz="-${wheel_offset} ${reflect*wheel_track/2} 0.0" rpy="${-1*reflect*pi/2} 0.0 0.0"/>
         <axis xyz="0.0 0.0 ${reflect}">
      </joint>
   </xacro:macro>
```
The joint sub-element `<axis xyz="..." />` defines the (rot./trans.) joint axis.
It is possible to define other attributes, e.g. limits, for more details see https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html.

After creating the macro files and the macro, it can be included in the main robot description. A macro can be used in another file, after including the macro file, as follows `<xacro:default_wheel [<list of params>] />`.
```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro"  name="diff_bot">

   <xacro:include filename="colours.urdf.xacro" />
   <xacro:include filename="body_macros.urdf.xacro" />

   <xacro:property name="wheel_track"  value="0.26" />

   ...

   <xacro:default_wheel prefix="left" parent="body_link" radius="${base_height/2+chassis_clearance}" tire_width="0.024" wheel_track="${wheel_track}" mass="0.5" reflect="1"/>
   <xacro:default_wheel prefix="right" parent="body_link" radius="${base_height/2+chassis_clearance}" tire_width="0.024" wheel_track="${wheel_track}" mass="0.5" reflect="-1"/>

</robot>
```
Adding one wheel to the base looks like this: 

<img src="./images/tf_robot_wheel_rviz2.PNG" alt="drawing" width="250"/>

in RViz. 

One last step is necessary for the complete description of the model - a ball caster to stabilise the mobile robot.
The robot model has only one ball caster, so no macro is necessary. The ball caster is just a support element, therefore, a fixed link is sufficient. (As you can see it is not necessary to add elements with their default values, e.g. origin with a zero pose.)
```xml
<link name="ball_caster">
   <visual>
      <geometry>
         <sphere radius="${chassis_clearance}" />
      </geometry>
      <material name="black" />
   </visual>
   <collision>
      <geometry>
         <sphere radius="${chassis_clearance}" />
      </geometry>
   </collision>
</link>

<joint name="ball_caster_joint" type="fixed">
   <parent link="body_link" />
   <child link="ball_caster" />
   <origin xyz="${base_radius*0.85} 0.0 ${-1*(base_height/2)}" />
</joint>
```
## Get Frame Information

A visual view can be taken with RViz2, as already done. It is also possible to get the transformation between two frames by accessing the TF2 by `ros2 run tf2_ros tf2_echo <child frame> <parent frame>`.

For further information see https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html or https://articulatedrobotics.xyz/ready-for-ros-7-urdf/.

### Exercise
1. Extend the mobile robot with a serial arm - you can choose the amount of joints, but at least build three joints + end-effector gripper;
Also, use new colours for the gripper and the links. Try to use what you already have!
2. Write a bringup launch file for the mobile manipulator. (Try to include RViz2 with the given configuration.)
3. Move the mobile manipulator (with a publisher or GUI or CLI).

:warning:
NOT FOR STUDENTS: SOLUTION to Exercise 1

see arm_macros.urdf.xacro, diff_bot_macros.urdf.xacro and diff_arm.urdf.xacro
:warning:

# Miscellaneous 

## VcXsrv
https://www.rz.uni-osnabrueck.de/Dienste/Computing/Application_Server/xserv.htm

## ROS 2 Launch
Helpful 
[https://roboticscasual.com/tutorial-ros2-launch-files-all-you-need-to-know/](https://roboticscasual.com/tutorial-ros2-launch-files-all-you-need-to-know/)