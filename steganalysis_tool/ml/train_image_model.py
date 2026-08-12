from pathlib import Path
import numpy as np
import cv2
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "dataset"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

def extract_features(path):
    image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if image is None:
        return None

    pixels = image.reshape(-1).astype(np.uint8)
    if len(pixels) > 2_000_000:
        pixels = pixels[:2_000_000]

    bits = pixels & 1
    p = float(np.mean(bits))
    entropy = 0.0
    for prob in (p, 1-p):
        if prob > 0:
            entropy -= prob * np.log2(prob)

    transitions = float(np.mean(bits[:-1] != bits[1:])) if len(bits) > 1 else 0.0

    h, w = image.shape
    scale = min(1.0, 512.0 / max(h, w))
    if scale < 1.0:
        image = cv2.resize(image, (int(w*scale), int(h*scale)))

    gray = np.float32(image) / 255.0
    h, w = gray.shape
    h -= h % 8
    w -= w % 8
    gray = gray[:h, :w]

    ratios = []
    if h >= 8 and w >= 8:
        for y in range(0, h, 8):
            for x in range(0, w, 8):
                dct = cv2.dct(gray[y:y+8, x:x+8])
                energy = dct ** 2
                ratios.append(float(np.sum(energy[2:,2:]) / (np.sum(energy)+1e-12)))

    dct_ratio = float(np.mean(ratios)) if ratios else 0.0
    return [p, entropy, transitions, dct_ratio]

def load_folder(folder, label):
    X, y = [], []
    if not folder.exists():
        return X, y

    for path in folder.iterdir():
        if path.suffix.lower() not in {".jpg",".jpeg",".png",".bmp",".tif",".tiff"}:
            continue
        f = extract_features(path)
        if f is not None:
            X.append(f)
            y.append(label)
    return X, y

X0, y0 = load_folder(DATASET / "cover", 0)
X1, y1 = load_folder(DATASET / "stego", 1)

X = np.array(X0 + X1, dtype=float)
y = np.array(y0 + y1, dtype=int)

if len(X) < 20 or len(set(y.tolist())) < 2:
    raise SystemExit(
        "Need at least 20 readable images and both dataset/cover and dataset/stego classes."
    )

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=250,
    random_state=42,
    class_weight="balanced"
)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, pred), 4))
print(classification_report(y_test, pred, target_names=["cover", "stego"]))

joblib.dump(model, MODEL_DIR / "image_rf.joblib")
print("Saved:", MODEL_DIR / "image_rf.joblib")
