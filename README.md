# PDE3802 - AI in Robotics Coursework 2

## Project Overview

For this coursework, I worked on an object detection and 3D pose
estimation system using a Raspberry Pi, computer vision and ROS2.

The objective was to detect five physical objects, estimate their
poses and visualise their positions using TF frames in RViz2.

I successfully implemented and tested the two-object ArUco system.
I also prepared a dataset for the three remaining markerless objects,
I completed model training and offline testing, although reliable live markerless pose tracking was not achieved.

## Objects Selected

| Object | Detection method | Progress |
|---|---|---|
| Weetabix cereal carton | ArUco ID 0 | Working and tested |
| Additional Mathematics book | ArUco ID 1 | Working and tested |
| Toothpaste box | Markerless | Dataset prepared |
| iPhone box | Markerless | Dataset prepared |
| Perfume box | Markerless | Dataset prepared |

## Hardware and Software

For my project, I used:

- Raspberry Pi 4B with 8 GB RAM
- Debian 13 ARM64
- Laptop webcam
- Python and OpenCV
- Docker
- ROS2 Jazzy
- RViz2

I used my laptop webcam as an alternative camera input following
difficulties with the PiCamera ribbon connection.

## System Design

The laptop webcam captures images and sends them through an MJPEG
stream. I used a reverse SSH tunnel to make the stream accessible
to the Raspberry Pi.

The ROS2 pose estimation node processes the images, detects the
ArUco markers, estimates their poses and publishes the corresponding
TF frames.

The results are then visualised in RViz2.

## Repository Structure

```text
workspace/
&#x20; docker/
&#x20; pde3802_pose/
&#x20;   config/
&#x20;   launch/
&#x20;   models/
&#x20;   pde3802_pose/
&#x20;   rviz/
&#x20; tools/
```

I retained the lecturer's starter README inside the workspace
directory.

## Installation and Setup

My Raspberry Pi deployment uses the Docker container `ros_cw2`
with ROS2 Jazzy and ROS_DOMAIN_ID 18.

The supplied Dockerfile and Compose configuration can be used to
prepare the container environment.

For a new installation, the ROS2 package must be copied into the
host workspace's `src` directory. The host workspace path in
`compose.yaml` must also match the installation environment.

From the `workspace/docker` directory:

```bash
docker build -t pde3802/ros:jazzy-vision .
docker compose up -d
```

Access the Docker container:

```bash
docker exec -it ros_cw2 bash
```

Build and source the workspace:

```bash
cd /root/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

I verified the existing deployment, but did not perform a complete
fresh installation on another device.

## Running the Project

### Step 1 – Start the webcam bridge

On my Windows laptop, I used the following commands in Anaconda Prompt:

```bat
call "%USERPROFILE%\\pde3802_cw2_camera\\Scripts\\activate.bat"
python -u "%USERPROFILE%\\pde3802_cw2_camera\\webcam_bridge_test.py"
```

The webcam bridge script is included in the repository's `tools`
directory.

The webcam stream uses:

```text
http://127.0.0.1:8765/stream
```

### Step 2 – Connect to the Raspberry Pi

I used Windows PowerShell to establish the reverse SSH tunnel.

```powershell
ssh -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=3 -R 127.0.0.1:8765:127.0.0.1:8765 your_pi_user@your_pi_ip
```

Replace the username and IP address with the appropriate Raspberry Pi
connection details.

The connection must remain open while the webcam is being used.

### Step 3 – Run the pose estimation system

On the Raspberry Pi:

```bash
docker exec -it ros_cw2 bash
```

Inside the container:

```bash
cd /root/ros2_ws
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 launch pde3802_pose pose_demo.launch.py rviz:=false
```

### Step 4 – Open RViz2

I used RViz2 with the configuration provided in the ROS2 package
to visualise the object poses.

The configuration file is located at:

```text
/root/ros2_ws/src/pde3802_pose/rviz/pose_demo.rviz
```

The Raspberry Pi display and Xauthority authentication must be
configured correctly for RViz2 to run inside Docker.

## Expected Results

When the system is running correctly, it publishes:

- Annotated camera images on `/object_pose/image`.
- The `tagged_box` TF frame.
- The `tagged_book` TF frame.
- Object poses relative to `camera_optical_frame`.

I used the `DICT_5X5_100` ArUco dictionary with markers having
a measured black-square length of 50 mm.

## Calibration and Testing

I calibrated the camera using images captured at 640 × 480.

Out of 25 calibration images, 24 were accepted. The RMS reprojection
error obtained was approximately 0.200 pixels.

This value represents the calibration reprojection error rather
than the absolute accuracy of the estimated 3D poses.

During testing, I successfully demonstrated:

- Detection of both ArUco objects.
- Object translation and rotation.
- Simultaneous detection of the two objects.
- Dynamic updates of their TF frames.
- Visualisation of the results in RViz2.

## Markerless Dataset

For the markerless part of the coursework, I collected 180
photographs and selected 64 images after screening them.

| Image category | Selected images |
|---|---:|
| Toothpaste box | 16 |
| iPhone box | 17 |
| Perfume box | 18 |
| Mixed scenes | 6 |
| Background scenes | 7 |
| Total | 64 |

I prepared three object classes in Roboflow, with six keypoints
and seven skeleton connections for each class.

I uploaded the selected images, but was unable to complete the
annotation, model training and deployment before the deadline.

The original photographs are preserved privately and are not
included in this repository.

## Troubleshooting

| Problem | Possible solution |
|---|---|
| Webcam not working | Check the Windows camera permissions. |
| Stream not accessible | Check the webcam bridge and SSH tunnel. |
| Marker not detected | Check the lighting, visibility and marker configuration. |
| TF frame missing | Check that the ROS2 pose node is running. |
| RViz2 not opening | Check the Docker display and Xauthority configuration. |
| ROS2 communication problem | Check ROS_DOMAIN_ID. |

## Limitations

The main limitation of my implementation is that only the two
ArUco objects were successfully demonstrated.

The three markerless objects still require annotation, training,
model export and integration.

The laptop webcam substitution and the limited markerless dataset
are additional limitations.

The next stage of development would be to complete the YOLO-pose
model and integrate it with the existing ROS2 system.

## Individual Contribution

I completed the practical coursework activities individually,
including the environment configuration, camera setup, system testing,
dataset collection, demonstration recording and submission preparation.

I used the lecturer-provided starter code as the foundation for
the ROS2 system.

## Acknowledgements

I acknowledge the lecturer's starter code and laboratory materials.

I also used ChatGPT for technical guidance, troubleshooting,
command suggestions and assistance with preparing documentation.

The results reported in this project are based on the practical
work and tests I carried out.

## Demonstration Video

I recorded a demonstration of the working two-object ArUco system,
showing object movement, simultaneous detection, dynamic TF updates
and RViz2 visualisation.


[Watch the ArUco demonstration video](demo/PDE3802_CW2_ArUco_Baseline_Demo.mp4)


## Final Markerless Experiment - 18 December 2026

I manually annotated the three markerless object classes in Roboflow using
six physical keypoints per object. After excluding five mixed scenes with
potentially incomplete annotations, I retained 48 images:

- Training: 33 images
- Validation: 10 images
- Testing: 5 images

I trained a YOLO11n-pose model using Google Colab and a Tesla T4 GPU.
Training completed after 67 epochs, with the best checkpoint at epoch 52.

| Metric | Validation | Test |
|---|---:|---:|
| Bounding box mAP50 | 98.1% | 100.0% |
| Keypoint mAP50 | 32.9% | 88.8% |
| Keypoint mAP50-95 | 16.5% | 23.3% |

These results are preliminary because the dataset is small.

I exported the trained model to NCNN and verified that it produced six
keypoints per detected object. I also transferred the model to the
Raspberry Pi.

Using the original 640 x 480 photographs, camera calibration and the
lecturer-provided PnP helper, I obtained the following results:

| Object | Reprojection error |
|---|---:|
| iPhone box | 22.27 px |
| Perfume box | 11.59 px |
| Perfume box | 14.18 px |
| Perfume box | 11.32 px |
| Toothpaste box | 30.03 px |

All five exceeded the configured 8-pixel rejection threshold. Therefore,
reliable markerless 3D tracking was not achieved or verified in ROS2.

I preserved the working two-object ArUco implementation as the default
configuration rather than publishing unreliable transforms.

The trained PyTorch model and experimental results are available in
markerless_results/. The NCNN model is available in
workspace/pde3802_pose/models/day04_ncnn_model/.

The private dataset is not included in this public repository.

### Assistance and attribution

The project builds on the lecturer-provided starter code and Ultralytics
YOLO11 pretrained weights. ChatGPT assisted with technical troubleshooting,
configuration and command preparation, training guidance, and drafting
documentation and presentation materials. I collected and manually
annotated the photographs, executed the practical steps and recorded
the actual experimental results.
