# list of ros2 tags: https://hub.docker.com/r/osrf/ros/tags or https://hub.docker.com/_/ros/
# ros:jazzy-ros-base (https://github.com/osrf/docker_images/tree/master/ros/jazzy/ubuntu/noble/ros-base)
#     Virtual Size: ~ 430.85 Mb
#               (total size of all layers on-disk)
FROM ros:jazzy-ros-base

LABEL Name=helga_lab_ros2 Version=0.0.1

# install additional ROS packages
RUN apt-get -y update && apt-get install --no-install-recommends -y \ 
    ros-$ROS_DISTRO-turtlesim \
    ros-$ROS_DISTRO-key-teleop \
    ros-$ROS_DISTRO-rqt \
    ros-$ROS_DISTRO-rqt-topic \
    ros-$ROS_DISTRO-rqt-robot-steering \
    ros-$ROS_DISTRO-rqt-graph \
    ros-$ROS_DISTRO-rqt-msg \
    ros-$ROS_DISTRO-rqt-plot \
    ros-$ROS_DISTRO-rqt-publisher \
    ros-$ROS_DISTRO-rqt-service-caller \
    ros-$ROS_DISTRO-rqt-tf-tree \
    ros-$ROS_DISTRO-xacro \
    ros-$ROS_DISTRO-joint-state-publisher-gui \
    ros-$ROS_DISTRO-rviz2 \
    && rm -rf /var/lib/apt/lists/*

# CMD and ENTRYPOINT from ros-core container, see https://github.com/osrf/docker_images/blob/master/ros/galactic/ubuntu/focal/ros-core/Dockerfile
RUN sh -c 'echo "source /opt/ros/$ROS_DISTRO/setup.bash" >> ~/.bashrc'