import os
import json

def process_json_files(input_folder, output_folder):
    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Iterate over all JSON files in the input folder
    for input_file in os.listdir(input_folder):
        if input_file.endswith(".json"):
            input_json_path = os.path.join(input_folder, input_file)
            output_txt_path = os.path.join(output_folder, input_file.replace(".json", ".txt"))

            with open(input_json_path, "r") as f:
                data = json.load(f)

            frames = data["frames"]

            with open(output_txt_path, "w") as f_out:
                for frame_data in frames:
                    frame_id = frame_data["frame_id"] + 1  # MOT starts from 1
                    for det in frame_data["detections"]:
                        track_id = det["track_id"]
                        x1, y1, x2, y2 = det["bbox"]
                        width = x2 - x1
                        height = y2 - y1
                        conf = 1  # All GT are active
                        x, y, z = -1, -1, -1  # Not relevant for 2D
                        line = f"{frame_id},{track_id},{x1},{y1},{width},{height},{conf},{x},{y},{z}\n"
                        f_out.write(line)

    print("Conversion finished.")

in_folder = ("C:/Users/admin/Downloads/dense_annotations_v1/dense_annotations/S1/C1")
out_folder = "C:/Users/admin/Desktop/output_mot_format"
process_json_files(in_folder, out_folder)



