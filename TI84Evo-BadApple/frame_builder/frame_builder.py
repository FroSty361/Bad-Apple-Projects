import cv2
import sys
from pathlib import Path

def start(user_input: dict):
    video_path = Path(user_input["video_path"])

    if not video_path.exists():
        sys.exit(f"Video Path {video_path} Does Not Exist")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        sys.exit("Could Not Open Video")

    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        if user_input["is_half_fps"] and frame_count % 2 != 0:
            continue

        build_frame(frame, user_input)

    cap.release()

def build_frame(frame, user_input: dict):
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    if user_input["is_changing_scale"]:
        if user_input["width"] > 0 and user_input["height"] > 0: # Just Incase
            frame = cv2.resize(frame, (user_input["width"], user_input["height"]))

    output = ""

    for y in range(0, frame.shape[0]):
        for x in range(0, frame.shape[1]):
            value = frame[y, x]

            if value <= 127:
                output += "  "
            else:
                output += "1 "

        output += "\n"

    print(output)