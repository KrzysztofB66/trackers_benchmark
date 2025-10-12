import json
from pathlib import Path
import shutil
import os

def convert_json_to_mot(input_folder, output_folder):
    input_folder = Path(input_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    # Recursively find all JSON files
    for input_file in input_folder.rglob("*.json"):
        with open(input_file, "r") as f:
            data = json.load(f)

        info = data["info"]
        frames = data["frames"]

        seq_name = info["file_id"]

        # Preserve relative subfolder structure
        relative_path = input_file.relative_to(input_folder).parent
        seq_folder = output_folder / relative_path / seq_name
        gt_folder = seq_folder / "gt"
        gt_folder.mkdir(parents=True, exist_ok=True)

        # Write gt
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

        # Extract seqLength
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

        print(f"Converted: {input_file} -> {seq_folder}")



def only_processed_detections(detections_folder, ground_truth_folder):
    ground_truth_folder = Path(ground_truth_folder)
    detections_folder = Path(detections_folder)

    detection_files = {f.stem for f in detections_folder.glob("*.txt")}

    for gt_subfolder in ground_truth_folder.iterdir():
        if gt_subfolder.is_dir():
            if gt_subfolder.name not in detection_files:
                for sub in gt_subfolder.rglob("*"):
                    if sub.is_file():
                        sub.unlink()
                for sub in sorted(gt_subfolder.rglob("*"), reverse=True):
                    if sub.is_dir():
                        sub.rmdir()
                gt_subfolder.rmdir()

def copy_matching_files(names_folder, source_root, destination_folder):
    names_folder = Path(names_folder)
    source_root = Path(source_root)
    destination_folder = Path(destination_folder)
    destination_folder.mkdir(parents=True, exist_ok=True)

    # Collect base names (no extension) from the names folder
    target_names = {f.stem for f in names_folder.iterdir() if f.is_file()}
    print(f"Loaded {len(target_names)} target base names from {names_folder}")

    matched = 0

    # Walk through source_root recursively
    for root, _, files in os.walk(source_root):
        for file in files:
            if Path(file).stem in target_names:
                src_path = Path(root) / file
                dst_path = destination_folder / file
                shutil.copy2(src_path, dst_path)
                matched += 1
                print(f"Copied: {file}")

    print(f"\nDone! Copied {matched} files to {destination_folder}")

def generate_seqmap(input_folder, output_file):
    input_folder = Path(input_folder)
    output_file = Path(output_file)

    # List all subdirectories
    subfolders = sorted([f.name for f in input_folder.iterdir() if f.is_dir()])

    if not subfolders:
        print(f"No subfolders found in {input_folder}")
        return

    # Write to seqmap file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("name\n")
        for name in subfolders:
            f.write(f"{name}\n")

    print(f"✅ seqmap file created at: {output_file}")
    print(f"Included {len(subfolders)} sequences.")


if __name__ == "__main__":
    in_folder = "/media/user/gembird/Mammalps/dense_annotations_v1/dense_annotations/"
    out_folder = "/home/user/Desktop/Mot_dense_anno_txt"
    # convert_json_to_mot(in_folder, out_folder)
    # only_processed_detections("/home/user/Desktop/Detection_results", "/home/user/Desktop/Mot_dense_anno_txt")

    #copy_matching_files( "/home/user/Desktop/benchmark_split_detection_output/unique_ids", "/home/user/Downloads/dense_annotations", "/home/user/Desktop/data_benchmark_split/ground_truths/unique_ids" )

    # convert_json_to_mot("/home/user/Desktop/benchmark_split_results/ground_truths", "/home/user/Desktop/benchmark_split_results/ground_truths")
    generate_seqmap("/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/mammalpsMOT-jumping",
                    "/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/seqmaps/mammalpsMOT-jumping.txt")
    generate_seqmap("/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/mammalpsMOT-running",
                    "/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/seqmaps/mammalpsMOT-running.txt")
    generate_seqmap("/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/mammalpsMOT-occlusions",
                    "/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/seqmaps/mammalpsMOT-occlussions.txt")
    generate_seqmap("/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/mammalpsMOT-unique_ids",
                    "/home/user/Desktop/trackers_benchmark/TrackEval/data/gt/mot_challenge/seqmaps/mammalpsMOT-unique_ids.txt")
