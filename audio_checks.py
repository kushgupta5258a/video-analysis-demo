import librosa
import numpy as np

def audio_quality(audio_path):
    y, sr = librosa.load(audio_path, sr=None)

    rms = librosa.feature.rms(y=y)[0]
    rms_db = librosa.amplitude_to_db(rms, ref=np.max)

    speech_db = np.percentile(rms_db, 90)
    noise_db = np.percentile(rms_db, 10)
    snr = speech_db - noise_db

    return {
        "speech_db": speech_db,
        "noise_db": noise_db,
        "snr": snr
    }
