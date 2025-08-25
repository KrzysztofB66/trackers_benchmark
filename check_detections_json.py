import json
from pathlib import Path


def find_json_with_detections(input_dir, result_file):
    input_dir = Path(input_dir)
    json_files = list(input_dir.rglob("*.json"))
    matching_files = []

    for json_file in json_files:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        frames = data.get("frames", [])
        if any(frame.get("detections") for frame in frames):
            matching_files.append(json_file.stem)

    with open(result_file, "w", encoding="utf-8") as out:
        out.write("\n".join(matching_files))


if __name__ == "__main__":
    input_dir = "C:/Users/admin/Downloads/dense_annotations_v1/dense_annotations"
    result_file = "videos_with_detections.txt"
    # find_json_with_detections(input_dir, result_file)
    json_files = list(Path(input_dir).rglob("*.json"))
    print(len(json_files))