# highlights.py
from moviepy.editor import VideoFileClip
import cv2
import numpy as np
import librosa
from scipy.signal import resample
import heapq
import os

def generate_highlights(video_path: str, output_folder: str = "output_folder", num_highlights: int = 5):
    """
    Takes a video file, detects highlight segments, and outputs a highlights video.
    """
    clip = VideoFileClip(video_path)
    print(f"🎞️ Processing: {video_path}")
    print(f"Duration: {clip.duration:.2f}s, FPS: {clip.fps}")

    # --- Motion detection ---
    cap = cv2.VideoCapture(video_path)
    motion_scores = []

    ret, prev_frame = cap.read()
    if not ret:
        raise ValueError("Error reading first frame.")

    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        diff = cv2.absdiff(gray, prev_gray)
        motion_score = np.sum(diff)
        motion_scores.append(motion_score)
        prev_gray = gray

    cap.release()

    motion_scores = np.array(motion_scores)
    motion_scores = (motion_scores - motion_scores.min()) / (motion_scores.max() - motion_scores.min() + 1e-6)

    # --- Audio energy detection ---
    audio, sr = librosa.load(video_path, sr=None)
    energy = librosa.feature.rms(y=audio)[0]
    frames = range(len(energy))
    times = librosa.frames_to_time(frames, sr=sr)
    energy = (energy - energy.min()) / (energy.max() - energy.min() + 1e-6)

    # --- Combine signals ---
    motion_resampled = resample(motion_scores, len(energy))
    combined = 0.6 * motion_resampled + 0.4 * energy

    # --- Peak selection ---
    peak_indices = heapq.nlargest(num_highlights, range(len(combined)), combined.__getitem__)
    highlight_times = sorted([times[i] for i in peak_indices])

    print("✨ Highlight times (s):", highlight_times)

    # --- Clip extraction ---
    output_clips = []
    for t in highlight_times:
        start = max(t - 5, 0)
        end = min(t + 5, clip.duration)
        subclip = clip.subclip(start, end)
        output_clips.append(subclip)

    if output_clips:
        final = sum(output_clips)
        output_path = os.path.join(output_folder, "highlights_combined.mp4")
        final.write_videofile(output_path, codec="libx264")
        print(f"✅ Highlights saved to: {output_path}")
    else:
        print("⚠️ No highlights detected.")
