from pathlib import Path
import math
import numpy as np
import cv2
from .scoring import risk_label, clamp

try:
    import joblib
except Exception:
    joblib = None

MODEL_PATH = Path("models/image_rf.joblib")

def _load_gray(path):
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("The image could not be decoded.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return image, gray

def _lsb_features(gray):
    # Use a bounded sample to keep analysis fast.
    pixels = gray.reshape(-1)
    if pixels.size > 2_000_000:
        pixels = pixels[:2_000_000]

    bits = pixels & 1
    p = float(np.mean(bits))
    entropy = 0.0
    for prob in (p, 1 - p):
        if prob > 0:
            entropy -= prob * math.log2(prob)

    # Adjacent-bit transition rate. Random-looking LSBs tend to have
    # a transition rate closer to 0.5.
    transitions = float(np.mean(bits[:-1] != bits[1:])) if len(bits) > 1 else 0.0

    # A simple LSB-plane histogram balance indicator.
    balance = 1.0 - abs(p - 0.5) * 2.0

    # Heuristic score: high entropy, high transition rate and balance
    # can be suspicious, but none is proof of steganography.
    entropy_score = max(0.0, min(100.0, (entropy / 1.0) * 100.0))
    transition_score = max(0.0, min(100.0, (transitions / 0.5) * 100.0))
    balance_score = max(0.0, min(100.0, balance * 100.0))

    heuristic = (
        0.35 * entropy_score +
        0.35 * transition_score +
        0.30 * balance_score
    )

    return {
        "lsb_one_ratio": round(p, 5),
        "lsb_entropy": round(entropy, 5),
        "lsb_transition_rate": round(transitions, 5),
        "lsb_balance_score": round(balance_score, 2),
        "lsb_heuristic_score": round(heuristic, 2),
    }

def _dct_features(gray):
    # Resize to a manageable size while preserving texture characteristics.
    h, w = gray.shape
    scale = min(1.0, 512.0 / max(h, w))
    if scale < 1.0:
        gray = cv2.resize(gray, (int(w * scale), int(h * scale)))

    gray = np.float32(gray) / 255.0
    h, w = gray.shape
    h -= h % 8
    w -= w % 8
    gray = gray[:h, :w]

    if h < 8 or w < 8:
        return {"dct_high_frequency_ratio": 0.0, "dct_score": 0.0}

    high = []
    total = []
    for y in range(0, h, 8):
        for x in range(0, w, 8):
            block = gray[y:y+8, x:x+8]
            dct = cv2.dct(block)
            energy = dct ** 2
            total.append(float(np.sum(energy)))
            high.append(float(np.sum(energy[2:, 2:])))

    total_energy = np.mean(total)
    high_energy = np.mean(high)
    ratio = high_energy / (total_energy + 1e-12)

    # This is only a relative indicator, not a universal threshold.
    score = clamp(ratio * 250.0)

    return {
        "dct_high_frequency_ratio": round(float(ratio), 6),
        "dct_score": round(float(score), 2),
    }

def _ml_prediction(features):
    if joblib is None or not MODEL_PATH.exists():
        return None

    try:
        model = joblib.load(MODEL_PATH)
        vector = np.array([[
            features["lsb_one_ratio"],
            features["lsb_entropy"],
            features["lsb_transition_rate"],
            features["dct_high_frequency_ratio"],
        ]], dtype=float)

        if hasattr(model, "predict_proba"):
            probability = float(model.predict_proba(vector)[0, 1])
        else:
            probability = float(model.predict(vector)[0])

        return {
            "ml_stego_probability": round(probability, 4),
            "ml_score": round(clamp(probability * 100), 2),
        }
    except Exception:
        return None

def analyze_image(path):
    image, gray = _load_gray(path)
    lsb = _lsb_features(gray)
    dct = _dct_features(gray)

    features = {**lsb, **dct}
    ml = _ml_prediction(features)

    # Heuristic weights. If an ML model exists, give it more influence.
    if ml:
        score = 0.45 * lsb["lsb_heuristic_score"] + 0.20 * dct["dct_score"] + 0.35 * ml["ml_score"]
    else:
        score = 0.65 * lsb["lsb_heuristic_score"] + 0.35 * dct["dct_score"]

    score = round(clamp(score), 2)

    findings = []
    if lsb["lsb_one_ratio"] > 0.48 and lsb["lsb_one_ratio"] < 0.52:
        findings.append("LSB plane is close to balanced.")
    if lsb["lsb_transition_rate"] > 0.48:
        findings.append("High LSB transition rate detected.")
    if dct["dct_high_frequency_ratio"] > 0.12:
        findings.append("Relatively high DCT high-frequency energy detected.")
    if ml:
        findings.append("Machine-learning classifier was available and used.")
    else:
        findings.append("No trained ML model found; heuristic analysis was used.")

    return {
        "file_type": "image",
        "dimensions": f"{image.shape[1]} x {image.shape[0]}",
        "risk_score": score,
        "risk_label": risk_label(score),
        "findings": findings,
        "features": features | (ml or {}),
        "note": "Indicators suggest possible steganographic manipulation; they do not prove hidden data."
    }
