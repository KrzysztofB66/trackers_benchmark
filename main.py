# import os
# import cv2
# from ultralytics import YOLO
#
# # --- Configuration ---
# # Path to the folder containing your videos
# VIDEO_FOLDER = r"D:\mammalps_v1\raw_videos\S1\C1"
# # Path to the folder where you want to save the output images
# OUTPUT_FOLDER = r"D:\output_img"
# # Number of frames to skip after an object is detected
# FRAMES_TO_SKIP = 5
# # The YOLO model to use (e.g., 'yolov8n.pt' for a small model)
# YOLO_MODEL = YOLO("yolov8n.pt")
#
# # Create the output folder if it doesn't exist
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)
#
#
# def process_videos(video_folder, output_folder, model, frames_to_skip):
#     if not os.path.isdir(video_folder):
#         print(f"Error: The specified video folder does not exist or is not a directory: {video_folder}")
#         return
#
#     try:
#         video_files = [f for f in os.listdir(video_folder) if f.lower().endswith(('.mp4', '.avi', '.mov', '.mkv'))]
#     except OSError as e:
#         print(f"Permission Error: Could not list contents of folder {video_folder}. Please check your permissions.")
#         print(f"Original Error: {e}")
#         return
#
#     if not video_files:
#         print("No video files found in the specified folder.")
#         return
#
#     for video_file in video_files:
#         video_path = os.path.join(video_folder, video_file)
#         print(f"Processing video: {video_file}")
#
#         cap = cv2.VideoCapture(video_path)
#         frame_number = 0
#         detection_found = False
#
#         while cap.isOpened():
#             ret, frame = cap.read()
#             if not ret:
#                 break
#
#             results = model(frame, verbose=False)
#             object_detected = len(results[0].boxes) > 0
#
#             if object_detected:
#                 print(f"Object detected in frame {frame_number} of {video_file}. Saving frame...")
#                 image_name = f"{os.path.splitext(video_file)[0]}_frame_{frame_number}.jpg"
#                 save_path = os.path.join(output_folder, image_name)
#                 cv2.imwrite(save_path, frame)
#
#                 print(f"Saved: {save_path}")
#
#                 detection_found = True
#                 break
#
#             frame_number += 1
#             cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number + frames_to_skip)
#
#         cap.release()
#
#         # If a detection was found, skip the rest of this video's processing
#         if detection_found:
#             continue
#
#     print("All videos have been processed.")
#
# if __name__ == "__main__":
#     process_videos(VIDEO_FOLDER, OUTPUT_FOLDER, YOLO_MODEL, FRAMES_TO_SKIP)

# import os
#
# # 1. Specify the directory you want to scan
# #    (e.g., the current directory)
# directory_path = r'C:\Users\admin\Desktop\sample\data\mammalps'
#
# # 2. Get a list of all items in the directory
# all_items = os.listdir(directory_path)
#
# # 3. Filter the list to include only folders
# #    This uses a list comprehension for efficiency
# folders = [item for item in all_items if os.path.isdir(os.path.join(directory_path, item))]
#
# # 4. Define the name of the output text file
# output_file = 'mammalps_seqmap.txt'
#
# # 5. Save the list of folders to the text file
# try:
#     with open(output_file, 'w') as f:
#         for folder_name in folders:
#             f.write(folder_name + '\n')
#     print(f"Successfully saved {len(folders)} folder names to {output_file}")
# except IOError as e:
#     print(f"Error writing to file: {e}")

import os

print(os.listdir(r"C:\Users\admin\Downloads\dense_annotations_v1\dense_annotations\S1\C1"))