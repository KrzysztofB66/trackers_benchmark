import cv2
import numpy as np
from yolox.tracker.byte_tracker import BYTETracker
from ultralytics import YOLO


class ByteTrackArgs:
    def __init__(self):
        self.track_thresh = 0.5
        self.track_buffer = 30
        self.match_thresh = 0.8
        self.aspect_ratio_thresh = 1.6
        self.min_box_area = 10
        self.mot20 = False


def run_bytetrack(video_path, detection_file, output_path=None):
    # Initialize tracker
    args = ByteTrackArgs()
    tracker = BYTETracker(args, frame_rate=30)

    # Open video
    cap = cv2.VideoCapture(video_path)
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Initialize video writer
    if output_path:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    # Load detection file
    with open(detection_file, 'r') as f:
        lines = f.readlines()

    # Parse width/height from last line
    last_line = lines[-1].strip().split(',')
    if len(last_line) >= 2:
        det_width = int(last_line[0].strip())
        det_height = int(last_line[1].strip())

    frame_id = 1
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Get detections for this frame
        frame_boxes = []
        for line in lines[:-1]:
            parts = line.strip().split(',')
            if len(parts) >= 6 and int(parts[0]) == frame_id:
                x1 = float(parts[1])
                y1 = float(parts[2])
                x2 = float(parts[3])
                y2 = float(parts[4])
                score = float(parts[5])
                frame_boxes.append([x1, y1, x2, y2, score])

        if frame_boxes:
            detections = np.array(frame_boxes, dtype=np.float32)
            online_targets = tracker.update(detections, [det_height, det_width], [det_height, det_width])

            # Draw tracking results
            for track in online_targets:
                track_id = track.track_id
                x1, y1, x2, y2 = map(int, track.tlbr)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f'ID: {track_id}', (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        # Save frame
        if output_path:
            out.write(frame)

        cv2.imshow("ByteTrack", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        frame_id += 1

    cap.release()
    if output_path:
        out.release()
    cv2.destroyAllWindows()


# Example usage
run_bytetrack("/home/user/Desktop/sample/S1_C1_E105_V0300.mp4",
              "/home/user/Desktop/detections_output/detections.txt",
              "/home/user/Desktop/output_bytetrack.mp4")
