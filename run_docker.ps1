Set-Variable -Name IMAGE    -Value helga_lab_ros2_base
Set-Variable -Name DISPLAY  -Value "host.docker.internal:0.0"
Set-Variable -Name CUR_PATH -Value (Get-Location)
Set-Variable -Name CUR_DIR  -Value (Split-Path -Path $CUR_PATH -Leaf)

Set-Variable -Name CON_NAME   -Value helga_lab_ros2_base_con
Set-Variable -Name HOST_NAME  -Value hal

Set-Variable -Name TMP_DIR    -Value "tmp_transfer"
Set-Variable -Name LAUNCH_DIR -Value "launch_examples"
Set-Variable -Name PUB_DIR    -Value "publisher_examples"
Set-Variable -Name URDF_DIR   -Value "urdf_examples"

Set-Variable -Name PUB_PY_CV -Value "circle_vel_publisher_py"
Set-Variable -Name PUB_CV    -Value "circle_vel_publisher_cpp"
Set-Variable -Name PUB_FV    -Value "figure_vel_publisher_cpp"
Set-Variable -Name URDF_DB   -Value "diff_bot_description"
Set-Variable -Name URDF_DAB  -Value "diff_arm_description"

$XServer = Get-Process -Name VcXsrv -ErrorAction SilentlyContinue

if($XServer) {
    echo "X Server is already running"
} else {
    Start-Process -FilePath 'C:\Program Files\VcXsrv\xlaunch.exe' -ArgumentList "-run .\config_ROS.xlaunch"
}

If (Test-Path -Path $TMP_DIR) {
    Write-Host "Rosbag directory found!"
} Else {
    New-Item -ItemType Directory -Force -Path $TMP_DIR
}

# includes the docker container to the host network, port-mapping does not take effect
# -t                  ... Allocate a pseudo-tty
# -i                  ... Keep STDIN open even if not attached
# --privileged        ... a “privileged” container is given access to all devices on the host
# --rm                ... automatically clean up the container and remove the file system when the container exits
# --network host      ... bridges the container network to the host network
# -e DISPLAY=$DISPLAY ... maps an environment variable
# --name              ... Container name
# --hostname          ... Container hostname
# --mount type=bind   ... maps a directory at the container to a directory at the host
docker run -it --rm `
    -e DISPLAY=$DISPLAY `
    --name $CON_NAME `
    --hostname $HOST_NAME `
    --mount type=bind,source=$CUR_PATH\$PUB_DIR\$PUB_PY_CV,target=/ros_ws/src/$PUB_PY_CV `
    --mount type=bind,source=$CUR_PATH\$PUB_DIR\$PUB_CV,target=/ros_ws/src/$PUB_CV `
    --mount type=bind,source=$CUR_PATH\$PUB_DIR\$PUB_FV,target=/ros_ws/src/$PUB_FV `
    --mount type=bind,source=$CUR_PATH\$URDF_DIR\$URDF_DB,target=/ros_ws/src/$URDF_DB `
    --mount type=bind,source=$CUR_PATH\$URDF_DIR\$URDF_DAB,target=/ros_ws/src/$URDF_DAB `
    --mount type=bind,source=$CUR_PATH\$LAUNCH_DIR,target=/$LAUNCH_DIR/ `
    --mount type=bind,source=$CUR_PATH\configurations,target=/configurations/ `
    --add-host $HOST_NAME":127.0.100.1" `
    "${IMAGE}"