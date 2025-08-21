import os
from ultralytics import YOLO

model = YOLO("C:/Users/admin/Documents/Vision_ai/TrapperAI.pt")
video_path = "C:/Users/admin/Documents/Vision_ai/Example_videos/S1_C1_E10_V0031.mp4"

output_dir = "C:/Users/admin/Documents/Vision_ai/output/mot_results"
mot_output_path = os.path.join(output_dir, "results.txt")
os.makedirs(output_dir, exist_ok=True)

results = model.track(source=video_path, tracker="bytetrack.yaml")

with open(mot_output_path, "w") as mot_file:
    for frame_num, result in enumerate(results, start=1):
        boxes = result.boxes
        if boxes is not None and boxes.id is not None:
            xywh = boxes.xywh.cpu().numpy()   #x_center, y_center, w, h
            confs = boxes.conf.cpu().numpy()  #confidence
            ids = boxes.id.cpu().numpy()      #track ID
            for (xc, yc, w, h, conf, track_id) in zip(
                xywh[:, 0], xywh[:, 1], xywh[:, 2], xywh[:, 3], confs, ids
            ):
                x_left = xc - w / 2
                y_top = yc - h / 2
                line = f"{frame_num},{int(track_id)},{x_left:.0f},{y_top:.0f},{w:.0f},{h:.2f},{conf:.4f},1\n"
                mot_file.write(line)

