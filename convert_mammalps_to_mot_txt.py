import json
from pathlib import Path

# def process_json_files(input_folder, output_folder):
#     # Create output folder if it doesn't exist
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)
#
#     # Iterate over all JSON files in the input folder
#     for input_file in os.listdir(input_folder):
#         if input_file.endswith(".json"):
#             input_json_path = os.path.join(input_folder, input_file)
#             output_txt_path = os.path.join(output_folder, input_file.replace(".json", ".txt"))
#
#             with open(input_json_path, "r") as f:
#                 data = json.load(f)
#
#             frames = data["frames"]
#
#             with open(output_txt_path, "w") as f_out:
#                 for frame_data in frames:
#                     frame_id = frame_data["frame_id"] + 1  # MOT starts from 1
#                     for det in frame_data["detections"]:
#                         track_id = det["track_id"]
#                         x1, y1, x2, y2 = det["bbox"]
#                         width = x2 - x1
#                         height = y2 - y1
#                         conf = 1
#                         line = f"{frame_id},{track_id},{x1},{y1},{width},{height},{conf},1,1\n"
#                         f_out.write(line)
#
#     print("Conversion finished.")

def convert_json_to_mot(input_folder, output_folder):
    input_folder = Path(input_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    for input_file in input_folder.glob("*.json"):
        with open(input_file, "r") as f:
            data = json.load(f)

        info = data["info"]
        frames = data["frames"]

        # MOT sequence name = file_id (e.g. S1_C2_E244_V0557)
        seq_name = info["file_id"]
        seq_folder = output_folder / seq_name
        gt_folder = seq_folder / "gt"
        gt_folder.mkdir(parents=True, exist_ok=True)

        # Write gt/gt.txt
        gt_file = gt_folder / "gt.txt"
        with open(gt_file, "w") as f_out:
            for frame_data in frames:
                frame_id = frame_data["frame_id"] + 1  # MOT frames start at 1
                for det in frame_data["detections"]:
                    track_id = det["track_id"]
                    x1, y1, x2, y2 = det["bbox"]
                    width = x2 - x1
                    height = y2 - y1
                    conf = 1
                    line = f"{frame_id},{track_id},{x1},{y1},{width},{height},{conf},1,1\n"
                    f_out.write(line)

        # Extract seqLength (from num_frames or last frame id +1)
        if "num_frames" in info:
            seq_length = info["num_frames"]
        elif frames:
            seq_length = frames[-1]["frame_id"] + 1
        else:
            seq_length = 0



        # Write seqinfo.ini
        seqinfo_file = seq_folder / "seqinfo.ini"
        with open(seqinfo_file, "w") as f_info:
            f_info.write("[Sequence]\n")
            f_info.write(f"name={seq_name}\n")
            f_info.write(f"seqLength={seq_length}\n")



in_folder = "/home/user/Downloads/dense_annotations/S1/C2"
out_folder = "/home/user/Desktop/Mot_dense_anno_txt"
convert_json_to_mot(in_folder, out_folder)

def only_processed_detections(detections_folder, ground_truth_folder):
    ground_truth_folder = Path(ground_truth_folder)
    detections_folder = Path(detections_folder)

    detection_files = {f.stem for f in detections_folder.glob("*.txt")}

    for gt_subfolder in ground_truth_folder.iterdir():
        if gt_subfolder.is_dir():
            if gt_subfolder.name not in detection_files:
                # Remove whole ground truth folder if no matching detection file
                for sub in gt_subfolder.rglob("*"):
                    if sub.is_file():
                        sub.unlink()
                for sub in sorted(gt_subfolder.rglob("*"), reverse=True):
                    if sub.is_dir():
                        sub.rmdir()
                gt_subfolder.rmdir()

only_processed_detections("/home/user/Desktop/Detection_results", "/home/user/Desktop/Mot_dense_anno_txt")



