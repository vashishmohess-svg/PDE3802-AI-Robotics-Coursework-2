"""Markerless dataset acquisition through the CW2 webcam bridge.

Adapted from the lecturer-provided capture_images.py
and the coursework capture_stream_calib.py.
"""

import argparse
import re
import time
from pathlib import Path

import cv2

parser = argparse.ArgumentParser()
parser.add_argument("--name", required=True)
parser.add_argument("--session", required=True)
parser.add_argument("--count", type=int, default=20)
parser.add_argument("--interval", type=float, default=1.5)
args = parser.parse_args()

for value in (args.name, args.session):
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", value):
        parser.error("Invalid class or session name.")

if args.count < 1 or args.interval <= 0:
    parser.error("Count and interval must be positive.")

url = "http://127.0.0.1:8765/stream"

out = (
    Path("/root/ros2_ws/dataset/markerless_cw2")
    / args.name
    / args.session
)

if out.exists():
    raise SystemExit(f"Dataset already exists: {out}")

cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)
saved = 0

try:
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam stream.")

    out.mkdir(parents=True, exist_ok=False)

    print(f"Object: {args.name}")
    print(f"Session: {args.session}")
    print(f"Target: {args.count} images")
    print(f"Output: {out}")
    print("Capture starts in 5 seconds.")

    next_capture = time.monotonic() + 5

    while saved < args.count:
        ok, frame = cap.read()

        if not ok or frame is None:
            raise RuntimeError("Camera frame acquisition failed.")

        if frame.shape != (480, 640, 3):
            raise RuntimeError(f"Unexpected resolution: {frame.shape}")

        if time.monotonic() < next_capture:
            continue

        filename = f"{args.name}_{args.session}_{saved + 1:04d}.jpg"
        path = out / filename

        if not cv2.imwrite(str(path), frame):
            raise RuntimeError(f"Image save failed: {path}")

        saved += 1
        print(f"[{saved}/{args.count}] Saved {filename}")

        next_capture = time.monotonic() + args.interval

    print(f"Capture completed: {saved}/{args.count}")

finally:
    cap.release()
    print("Camera connection released.")
    print(f"Total images saved: {saved}")
