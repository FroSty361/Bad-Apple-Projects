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

    i = 0

    result = ""

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        if user_input["is_half_fps"] and frame_count % 2 != 0:
            continue

        result += build_frame(frame, user_input)

        i += 1

        print(f"{i} Frame{{s}} Built")

    result = compress_result(result)

    cap.release()

    save_result_to_output_file(result)

def save_result_to_output_file(result: str):
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / "output.txt"

    try:
        with open(file_path, "w") as f:
            f.write(result)
    except Exception as e:
        print(f"Error When Writing Result To File {file_path} {e}")

        return

    print(f"Result Written To {file_path}")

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

    return result

def compress_result(result: str) -> str:
    frames = result.strip("|").split("|")

    frames.append(" ") # To Reach The First Else On The Last Frame As "previous_frame"

    result = ""

    same_value_iterations = 0

    for i in range(1, len(frames)):
        frame = frames[i]
        previous_frame = frames[i - 1]

        if frame == previous_frame:
            same_value_iterations += 1
        else:
            if same_value_iterations > 0:
                result += f"{previous_frame}*{same_value_iterations}|"

                same_value_iterations = 0
            else:
                result += f"{frame}|"

    return result