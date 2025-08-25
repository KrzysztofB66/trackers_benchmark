from pathlib import Path
import json

def process_json_files(input_dir, output_dir):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    json_files = list(input_dir.rglob("*.json"))

    for json_file in json_files:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        frames = data["frames"]

        output_file_name = f"{json_file.stem}.txt"
        output_path = output_dir / output_file_name

        with open(output_path, "w") as f_out:
            for frame_data in frames:
                frame_id = frame_data["frame_id"] + 1
                for det in frame_data["detections"]:
                    track_id = det["track_id"]
                    x1, y1, x2, y2 = det["bbox"]
                    w = x2 - x1
                    h = y2 - y1
                    conf = 1
                    line = f"{frame_id},{track_id},{x1},{y1},{w},{h},{conf},1,1\n"
                    f_out.write(line)

if __name__ == "__main__":
    input_dir = "C:/Users/admin/Downloads/dense_annotations_v1/dense_annotations"
    output_dir = "C:/Users/admin/Desktop/output_mot_format"
    process_json_files(input_dir, output_dir)
    input_dir = Path("D:/Mammalps/mammalps_v1/raw_videos")
    videos = list(map(str, input_dir.rglob("*.mp4")))
    print(len(videos))