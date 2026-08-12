from flask import Flask, render_template, request, jsonify
from pathlib import Path
import uuid

from detector.image_detector import analyze_image
from detector.audio_detector import analyze_audio

app = Flask(__name__)
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED = {
    "jpg", "jpeg", "png", "bmp", "tif", "tiff",
    "wav", "mp3", "flac", "ogg", "m4a"
}

def allowed(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED

def analyze_file(path):
    ext = path.suffix.lower()
    if ext in {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}:
        return analyze_image(path)
    if ext in {".wav", ".mp3", ".flac", ".ogg", ".m4a"}:
        return analyze_audio(path)
    raise ValueError("Unsupported file type")

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    uploaded = request.files.get("file")
    if not uploaded or not uploaded.filename:
        return render_template("index.html", error="Please select a file.")

    if not allowed(uploaded.filename):
        return render_template("index.html", error="Unsupported file type.")

    suffix = Path(uploaded.filename).suffix.lower()
    path = UPLOAD_DIR / f"{uuid.uuid4().hex}{suffix}"
    uploaded.save(path)

    try:
        result = analyze_file(path)
        result["filename"] = uploaded.filename
        return render_template("index.html", result=result)
    except Exception as exc:
        return render_template("index.html", error=f"Analysis failed: {exc}")
    finally:
        try:
            path.unlink(missing_ok=True)
        except Exception:
            pass

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    uploaded = request.files.get("file")
    if not uploaded or not uploaded.filename:
        return jsonify({"error": "No file supplied"}), 400
    if not allowed(uploaded.filename):
        return jsonify({"error": "Unsupported file type"}), 400

    suffix = Path(uploaded.filename).suffix.lower()
    path = UPLOAD_DIR / f"{uuid.uuid4().hex}{suffix}"
    uploaded.save(path)

    try:
        result = analyze_file(path)
        result["filename"] = uploaded.filename
        return jsonify(result)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500
    finally:
        path.unlink(missing_ok=True)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
