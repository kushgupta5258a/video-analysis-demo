import subprocess
import config
from video_checks import *
from audio_checks import *
from transcribe_local import transcribe_audio
from llm_analysis import analyze_transcript
from email_generator import generate_email

VIDEO_PATH = "sample10.mp4"
AUDIO_PATH = "audio.wav"

# Step 1: Duration
duration = get_video_duration(VIDEO_PATH)
if not (config.MIN_VIDEO_SEC <= duration <= config.MAX_VIDEO_SEC):
    print(generate_email("reject", "Invalid video length"))
    exit()

# Step 2: Face detection
if face_in_frame_score(VIDEO_PATH) < config.FACE_RATIO_THRESHOLD:
    print(generate_email("reject", "Face not visible"))
    exit()

# Step 3: Lighting
if lighting_score(VIDEO_PATH) < config.LIGHTING_THRESHOLD:
    print(generate_email("reject", "Poor lighting"))
    exit()

# Step 4: Extract audio
subprocess.call(["ffmpeg", "-y", "-i", VIDEO_PATH, AUDIO_PATH])

# Step 5: Audio quality
aq = audio_quality(AUDIO_PATH)
if aq["speech_db"] < config.MIN_SPEECH_DB or aq["snr"] < config.MIN_SNR_DB:
    print(generate_email("reject", "Poor audio quality"))
    exit()

# Step 6: Transcribe
transcript = transcribe_audio(AUDIO_PATH)
print("Transcript:", transcript)

# Step 7: LLM analysis
analysis = analyze_transcript(transcript)
print("LLM Analysis:", analysis)

# Step 8: Final email
print(generate_email("accept"))
