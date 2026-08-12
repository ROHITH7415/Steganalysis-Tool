# Steganalysis Tool – Project Report

## 1. Title
**Steganalysis Tool (Hidden Data Detection)**

## 2. Abstract
Steganography hides information inside an apparently normal carrier such as an image or audio file. This project develops a defensive steganalysis application that examines digital media for statistical indicators associated with hidden information. The system combines least-significant-bit analysis, frequency-domain analysis, audio spectral analysis, and an optional machine-learning classifier. Results are presented as a risk score and supporting features.

## 3. Problem Statement
Traditional file inspection may not reveal data embedded through steganography. A security analyst therefore needs automated techniques that can screen media and highlight files that deserve deeper forensic examination.

## 4. Objectives
1. Detect statistical indicators of hidden data in images.
2. Analyze image LSB characteristics.
3. Analyze image frequency-domain characteristics using DCT.
4. Analyze audio spectral characteristics.
5. Support machine-learning classification.
6. Produce a simple risk score and report.
7. Provide a web interface and API for analysts.

## 5. Scope
The project is intended for defensive security analysis and academic research. It is a screening tool rather than a definitive forensic proof system.

## 6. Technology Stack
- Python
- Flask
- OpenCV
- NumPy
- Scikit-learn
- Joblib
- Librosa
- SoundFile
- HTML/CSS

## 7. System Modules
### Module 1 – File Upload
Accepts supported image and audio files.

### Module 2 – Image LSB Analysis
Examines LSB balance, entropy, and adjacent-bit transitions.

### Module 3 – Frequency-Domain Analysis
Uses 8x8 DCT blocks to estimate high-frequency energy.

### Module 4 – Audio Analysis
Extracts RMS, zero-crossing rate, spectral centroid, bandwidth, and spectral flatness.

### Module 5 – Machine Learning
A Random Forest classifier can be trained using labeled cover and stego datasets.

### Module 6 – Risk Scoring
Combines available indicators into a 0–100 screening score.

### Module 7 – Reporting
Displays findings and feature values through the web interface or JSON API.

## 8. Architecture

```text
User
  |
  v
Flask Web Interface / API
  |
  v
File Validation
  |
  +---- Image ----> LSB Analysis ----+
  |                                  |
  |                    DCT Analysis -+--> Risk Scoring --> Report
  |                                  |
  |                    ML Model -----+
  |
  +---- Audio ----> Librosa Features --> Risk Scoring --> Report
```

## 9. Functional Requirements
- Upload supported media.
- Validate file type.
- Analyze image/audio.
- Calculate statistical features.
- Optionally classify with ML.
- Display result.
- Return JSON through API.

## 10. Non-Functional Requirements
- Simple interface.
- Fast analysis for ordinary files.
- Modular Python code.
- Reproducible ML training.
- Clear limitations and warnings.

## 11. Dataset
For ML training, prepare two folders:
- `dataset/cover` – normal images.
- `dataset/stego` – images known to contain steganographic content.

Keep classes reasonably balanced and use a separate test set where possible.

## 12. Testing
Test cases:
1. Valid JPEG upload.
2. Valid PNG upload.
3. Valid WAV upload.
4. Unsupported file.
5. Corrupted file.
6. Empty upload.
7. ML model unavailable.
8. ML model available.
9. API request.
10. Large image.

## 13. Expected Output
The system returns:
- File type
- Dimensions or audio properties
- Risk score
- Risk label
- Feature values
- Findings
- ML probability when a trained model exists

## 14. Limitations
Statistical anomalies can occur naturally. Compression, image editing, camera processing, audio codecs, and ordinary noise can produce suspicious-looking features. Therefore the tool should not be treated as proof that hidden data exists.

## 15. Future Enhancements
- Richer steganalysis features.
- JPEG-specific analysis.
- Deep-learning steganalysis.
- Better audio steganalysis.
- Batch processing.
- PDF forensic reports.
- Hashing and evidence management.
- Analyst dashboard.
- Threshold calibration using validated datasets.

## 16. Conclusion
The Steganalysis Tool provides a practical academic implementation of hidden-data screening. By combining LSB statistics, frequency-domain analysis, audio features, and optional machine learning, it demonstrates how cybersecurity analysts can identify media that warrants deeper investigation.
