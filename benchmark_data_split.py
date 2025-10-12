import json
from pathlib import Path
from collections import defaultdict



def group_files_by_meteo(root_folder, output_folder):
    root_folder = Path(root_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    condition_to_files = defaultdict(list)

    # Walk through all subfolders and find json files
    for json_file in root_folder.rglob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            meteo_condition = data["info"]["attributes"].get("meteo_conditions", "unknown")
            file_name = data["info"]["file_id"]  # or "file_path" if you want relative video path

            condition_to_files[meteo_condition].append(file_name)

        except Exception as e:
            print(f"Skipping {json_file}: {e}")

    # Write results into separate txt files (per condition)
    for condition, files in condition_to_files.items():
        safe_name = condition.replace(" ", "_")  # make filenames safe
        txt_path = output_folder / f"{safe_name}.txt"
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(files))
        print(f"✅ Saved {len(files)} entries to {txt_path}")


def group_files_by_action(root_folder, output_folder):
    root_folder = Path(root_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    # action -> {file_id: frame_count}
    action_to_file_durations = defaultdict(lambda: defaultdict(int))

    for json_file in root_folder.rglob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            file_name = data["info"]["file_id"]

            for frame in data.get("frames", []):
                for det in frame.get("detections", []):
                    action = det["attributes"].get("action", "unknown")
                    if action.lower() != "walking":  # exclude walking
                        # Count this frame towards the file's duration for that action
                        action_to_file_durations[action][file_name] += 1

        except Exception as e:
            print(f"Skipping {json_file}: {e}")

    # Save results
    for action, file_durations in action_to_file_durations.items():
        safe_name = action.replace(" ", "_")
        txt_path = output_folder / f"{safe_name}.txt"
        with open(txt_path, "w", encoding="utf-8") as f:
            for file_name, duration in sorted(file_durations.items()):
                f.write(f"{file_name} {duration}\n")
        print(f"✅ Saved {len(file_durations)} entries under {txt_path}")

def group_files_by_unique_trackids(root_folder, output_folder):
    root_folder = Path(root_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    unique_count_to_files = defaultdict(set)

    # Search all JSON files in subfolders
    for json_file in root_folder.rglob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            file_name = data["info"]["file_id"]

            # collect unique track_ids
            track_ids = set()
            for frame in data.get("frames", []):
                for det in frame.get("detections", []):
                    track_id = det.get("track_id")
                    if track_id is not None:
                        track_ids.add(track_id)

            count_unique = len(track_ids)
            if count_unique > 0:
                unique_count_to_files[count_unique].add(file_name)

        except Exception as e:
            print(f"Skipping {json_file}: {e}")

    # Save results
    for count, files in unique_count_to_files.items():
        txt_path = output_folder / f"{count}.txt"
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(sorted(files)))
        print(f"✅ Saved {len(files)} entries under {txt_path}")


def save_mp4_names(folder_path, output_file="mp4_files.txt"):
    folder = Path(folder_path)

    # Find all .mp4 files
    mp4_files = sorted(folder.glob("*.mp4"))

    # Save only names
    with open(output_file, "w", encoding="utf-8") as f:
        for file in mp4_files:
            f.write(file.stem + "\n")

    print(f"Saved {len(mp4_files)} mp4 filenames to {output_file}")

def collect_txt_files(names_list_file, search_folder, output_folder):
    search_folder = Path(search_folder)
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    # Load target names from file (without extensions)
    with open(names_list_file, "r", encoding="utf-8") as f:
        target_names = set(line.strip() for line in f if line.strip())

    # Recursively find all .txt files
    for txt_file in search_folder.rglob("*.txt"):
        if txt_file.stem in target_names:
            # Destination path
            dest_file = output_folder / txt_file.name

            # Copy contents manually
            with open(txt_file, "r", encoding="utf-8") as src:
                content = src.read()
            with open(dest_file, "w", encoding="utf-8") as dst:
                dst.write(content)

            print(f"Copied: {txt_file} -> {dest_file}")

    print("Done!")

# Example usage
if __name__ == "__main__":
    annotations_path = "/media/user/gembird/Mammalps/dense_annotations_v1/dense_annotations"
    # group_files_by_meteo(annotations_path, "/home/user/Desktop/data_benchmark_split/meteo")
    group_files_by_action(annotations_path, "/home/user/Desktop/data_benchmark_split/action1")
    # group_files_by_unique_trackids(annotations_path, "/home/user/Desktop/data_benchmark_split/unique_trackids")

    folder = "./videos"  # change this to your folder path
    save_mp4_names(folder)

    names_list = "mp4_files.txt"  # file with names from previous script
    search_root = "./all_subfolders"  # folder containing subfolders with .txt files
    output_dir = "./collected_txts"  # destination folder
    collect_txt_files(names_list, search_root, output_dir)