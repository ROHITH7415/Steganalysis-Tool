# PPT – Steganalysis Tool (Hidden Data Detection)

## Slide 1 – Title
Steganalysis Tool (Hidden Data Detection)
- Team members
- College
- Department

## Slide 2 – Introduction
- Steganography hides information inside media.
- Normal file inspection may not expose hidden content.
- Steganalysis searches for statistical anomalies.

## Slide 3 – Problem Statement
- Hidden data can evade basic inspection.
- Manual analysis is time-consuming.
- Need an automated screening solution.

## Slide 4 – Objectives
- Detect image LSB anomalies.
- Detect frequency-domain anomalies.
- Analyze audio characteristics.
- Apply ML classification.
- Generate risk score.

## Slide 5 – Proposed System
User -> Upload -> Media Detection -> Feature Extraction -> ML/Heuristics -> Risk Score -> Report

## Slide 6 – Technology Stack
Python, Flask, OpenCV, NumPy, Scikit-learn, Librosa, Joblib, HTML/CSS

## Slide 7 – Image Analysis
- LSB one ratio
- LSB entropy
- Transition rate
- DCT high-frequency energy

## Slide 8 – Audio Analysis
- RMS
- Zero-crossing rate
- Spectral centroid
- Spectral bandwidth
- Spectral flatness

## Slide 9 – Machine Learning
- Cover and stego datasets
- Feature extraction
- Random Forest
- Train/test evaluation
- Probability output

## Slide 10 – User Interface
Show screenshots of:
- Upload page
- Analysis result
- Risk score
- Feature table

## Slide 11 – Testing
- Valid image
- Valid audio
- Unsupported file
- Corrupted file
- API test
- ML/no-ML test

## Slide 12 – Results
Insert actual accuracy and test results from your dataset. Do not invent results.

## Slide 13 – Limitations
- Statistical indicators are not proof.
- Dataset quality affects ML performance.
- Codec/compression artifacts may create false positives.

## Slide 14 – Future Scope
- Deep learning
- Batch analysis
- More media formats
- Forensic report generation
- Evidence management

## Slide 15 – Conclusion
The system provides an automated defensive screening workflow for identifying suspicious media.
