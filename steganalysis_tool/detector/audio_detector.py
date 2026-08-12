import numpy as np
import librosa
from .scoring import risk_label, clamp

def analyze_audio(path):
    y, sr = librosa.load(str(path), sr=None, mono=True, duration=120)

    if y.size == 0:
        raise ValueError("Audio contains no readable samples.")

    # Basic spectral statistics.
    rms = float(np.mean(librosa.feature.rms(y=y)))
    zcr = float(np.mean(librosa.feature.zero_crossing_rate(y)))
    centroid = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
    bandwidth = float(np.mean(librosa.feature.spectral_bandwidth(y=y, sr=sr)))
    flatness = float(np.mean(librosa.feature.spectral_flatness(y=y)))

    # A simple suspiciousness heuristic. It is intentionally conservative:
    # spectral flatness and unusual high-frequency/noise-like characteristics
    # can be associated with embedding, but also occur naturally in audio.
    flatness_score = clamp(flatness * 1000.0)
    zcr_score = clamp(zcr * 200.0)
    centroid_score = clamp((centroid / max(sr / 2, 1)) * 100.0)

    score = 0.35 * flatness_score + 0.30 * zcr_score + 0.35 * centroid_score
    score = round(clamp(score), 2)

    findings = [
        "Audio spectral statistics were extracted.",
        "High spectral flatness or noise-like characteristics can be suspicious, but are not proof of steganography."
    ]

    return {
        "file_type": "audio",
        "sample_rate": sr,
        "duration_seconds": round(float(len(y) / sr), 3),
        "risk_score": score,
        "risk_label": risk_label(score),
        "findings": findings,
        "features": {
            "rms": round(rms, 6),
            "zero_crossing_rate": round(zcr, 6),
            "spectral_centroid_hz": round(centroid, 3),
            "spectral_bandwidth_hz": round(bandwidth, 3),
            "spectral_flatness": round(flatness, 8),
        },
        "note": "Audio results are statistical indicators and should be validated with additional forensic methods."
    }
