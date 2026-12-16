FROM ros:jazzy-ros-base

# ROS packages and development tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    ros-jazzy-demo-nodes-cpp \
    ros-jazzy-demo-nodes-py \
    ros-jazzy-turtlesim \
    ros-jazzy-tf2-ros \
    ros-jazzy-tf2-tools \
    ros-jazzy-rviz2 \
    python3-pip \
    v4l-utils \
    nano less iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# NumPy compatibility with ROS2 Jazzy
RUN pip3 install --no-cache-dir --break-system-packages \
    "numpy<2"

# CPU-only PyTorch and Torchvision
RUN pip3 install --no-cache-dir --break-system-packages \
    torch torchvision \
    --index-url https://download.pytorch.org/whl/cpu

# Computer vision dependencies
RUN pip3 install --no-cache-dir --break-system-packages \
    "numpy<2" "opencv-python==4.11.0.86" ultralytics ncnn

# Automatically source ROS2 and workspace
RUN echo "source /opt/ros/jazzy/setup.bash" >> /root/.bashrc \
    && echo "[ -f /root/ros2_ws/install/setup.bash ] && source /root/ros2_ws/install/setup.bash" >> /root/.bashrc

WORKDIR /root/ros2_ws
CMD ["bash"]
