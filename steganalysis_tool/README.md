# Steganalysis Tool – Hidden Data Detection

A defensive cybersecurity project for detecting possible hidden information in digital images and audio.

## Features
- Image LSB statistical analysis
- Image frequency-domain (DCT) analysis
- Optional machine-learning classification using Scikit-learn
- Audio spectral analysis using Librosa
- Risk score and human-readable report
- Flask web interface
- JSON API endpoint
- Training script for an image Random Forest model

## Project structure

```text
steganalysis_tool/
├── app.py
├── requirements.txt
├── README.md
├── report.md
├── ppt_outline.md
├── detector/
│   ├── __init__.py
│   ├── image_detector.py
│   ├── audio_detector.py
│   └── scoring.py
├── ml/
│   └── train_image_model.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── uploads/
└── models/
```

## Installation

Python 3.10+ is recommended.

```bash
python -m venv venv
```

Linux/Kali:
```bash
source venv/bin/activate
```

Windows:
```powershell
venv\Scripts\activate
```

Install packages:

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open:

`http://127.0.0.1:5000`

## API

POST a file to:

`/api/analyze`

Example:

```bash
curl -X POST -F "file=@sample.jpg" http://127.0.0.1:5000/api/analyze
```

## ML training

Create:

```text
dataset/
├── cover/
└── stego/
```

Put labeled images in the two folders and run:

```bash
python ml/train_image_model.py
```

The trained model is saved to:

```text
models/image_rf.joblib
```

The web application automatically uses the model when it exists.

## Important limitation

Steganalysis cannot prove that a file contains hidden data from a few simple statistics alone. Results are indicators, not forensic proof. For real investigations, preserve the original file, calculate hashes, keep chain-of-custody records, and use multiple independent techniques.
