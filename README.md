# Emotion Detection Application

## Project Overview

This project implements an **Emotion Detection** application using the **Watson NLP** library. The application analyses text input and identifies the dominant emotion among: anger, disgust, fear, joy, and sadness.

## Project Structure

```
emotion_detector/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── README.md
```

## Features

- **Emotion Detection**: Analyses text to detect emotions using Watson NLP API
- **Output Formatting**: Returns structured emotion scores with dominant emotion
- **Web Deployment**: Flask-based web interface for easy interaction
- **Error Handling**: Gracefully handles blank/invalid inputs (returns status 400)
- **Unit Testing**: Comprehensive unit tests for all emotion categories
- **Static Code Analysis**: PEP8-compliant code with perfect pylint score

## Technologies Used

- Python 3
- Watson NLP (IBM Watson)
- Flask
- Pylint
- Unittest

## How to Run

1. Install dependencies:
   ```bash
   pip install flask requests pylint
   ```

2. Start the Flask server:
   ```bash
   python server.py
   ```

3. Open your browser and navigate to `http://localhost:5000`

## Running Unit Tests

```bash
python -m pytest test_emotion_detection.py -v
```

## Static Code Analysis

```bash
pylint server.py
```

## API Endpoint

- `GET /emotionDetector?textToAnalyse=<text>` — Returns emotion analysis for the given text

## Author

IBM Developer Skills Network - Final Project
