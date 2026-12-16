"""Capture calibration images from the CW2 webcam bridge.

Adapted acquisition method for the alternative laptop webcam.
The lecturer's original calibration algorithm remains unchanged.
"""

import time
from pathlib import Path

import cv2

URL = "http://127.0.0.1:8765/stream"
COUNT = 25
INTERVAL = 2.5

OUT = Path("/root/ros2_ws/dataset/calib_webcam_001")

cap = cv2.VideoCapture(URL, cv2.CAP_FFMPEG)

try:
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam stream")

    OUT.mkdir(parents=True, exist_ok=False)

    print("Camera stream connected.")
    print("Prepare the chessboard.")
    print("Capture starts in 5 seconds.")

    saved = 0
    next_capture = time.monotonic() + 5

    while saved < COUNT:
        ok, frame = cap.read()

        if not ok or frame is None:
            raise RuntimeError("Camera frame acquisition failed")

        if frame.shape != (480, 640, 3):
            raise RuntimeError(
                f"Unexpected image shape: {frame.shape}"
            )

        if time.monotonic() >= next_capture:
            path = OUT / f"calib_{saved + 1:03d}.jpg"

            if not cv2.imwrite(str(path), frame):
                raise RuntimeError("Image could not be saved")

            saved += 1
            print(f"[{saved}/{COUNT}] Saved {path.name}")

            next_capture = time.monotonic() + INTERVAL

    print("Calibration images captured:", saved)

finally:
    cap.release()
    print("Camera connection released.")