import sys
from frame_builder import start

def main():
    user_input = {}

    video_path = input("Input Video Path: ").strip()

    user_input["video_path"] = video_path

    user_input["is_changing_scale"] = True

    try:
        width = int(input("Integer. Input Width. Set To 0 Or Less For No Change: "))

        if width > 0:
            height = int(input("Integer. Input Height: "))

            user_input["width"] = width
            user_input["height"] = height
        else:
            user_input["is_changing_scale"] = False
    except ValueError:
        sys.exit("Must Be An Integer")

    is_half_fps = False

    is_half_fps_input = bool(input("Use Half FPS {y/n}: ").strip().lower())

    if is_half_fps_input == "y":
        is_half_fps = True

    user_input["is_half_fps"] = is_half_fps

    start(user_input)

if __name__ == "__main__":
    main()