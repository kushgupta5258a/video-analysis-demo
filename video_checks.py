import cv2
import numpy as np
import subprocess
import json

# Load Haar Cascade for face detection
FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def get_video_duration(video_path):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json", video_path
    ]
    output = subprocess.check_output(cmd)
    return float(json.loads(output)["format"]["duration"])


def face_in_frame_score(video_path, sample_fps=3):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    step = max(int(fps / sample_fps), 1)

    total_frames = 0
    face_frames = 0
    idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if idx % step == 0:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = FACE_CASCADE.detectMultiScale(
                gray,
                scaleFactor=1.2,
                minNeighbors=5,
                minSize=(60, 60)
            )
            total_frames += 1
            if len(faces) > 0:
                face_frames += 1

        idx += 1

    cap.release()
    return face_frames / max(total_frames, 1)


def lighting_score(video_path, sample_fps=3):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    step = max(int(fps / sample_fps), 1)

    brightness = []
    idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if idx % step == 0:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            brightness.append(gray.mean())

        idx += 1

    cap.release()
    return np.mean(brightness)
