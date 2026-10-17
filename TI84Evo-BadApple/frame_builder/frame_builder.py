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

    frame_count = -1

    result = ""

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        if user_input["is_half_fps"] and frame_count % 2 != 0:
            continue

        result += build_frame(frame, user_input)

    cap.release()

def build_frame(frame, user_input: dict) -> str:
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    if user_input["is_changing_scale"]:
        if user_input["width"] > 0 and user_input["height"] > 0: # Just Incase
            frame = cv2.resize(frame, (user_input["width"], user_input["height"]))

    result = ""

    last_value = frame[0, 0]
    if last_value <= 127:
        last_value = 0
    else:
        last_value = 1

    same_value_iterations = 1

    for y in range(0, frame.shape[0]):
        for x in range(0, frame.shape[1]):
            if y == 0 and x == 0:
                continue

            pixel = frame[y, x]

            value = 0

            if pixel <= 127:
                value = 0
            else:
                value = 1

            if value == last_value:
                same_value_iterations += 1
            else:
                if same_value_iterations > 0:
                    result += f"{last_value}{same_value_iterations}:"

                same_value_iterations = 1

            last_value = value

    if same_value_iterations > 0 and (last_value == 0 or last_value == 1):
        result += f"{last_value}{same_value_iterations}"

    result += "|" # Separates Frames

    print(result)

    return result