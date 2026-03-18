# Emotion Detection Application

This is a final project for the Coursera course on Python for Data Engineering. It implements an emotion detection application using IBM Watson NLP library.

## Features

- Emotion detection using Watson Natural Language Understanding
- Flask web server for API deployment
- Unit tests
- Error handling for invalid inputs
- Static code analysis with pylint (10/10 score)

## Installation

1. Clone the repository
2. Install dependencies: `pip install ibm-watson flask`
3. Set up Watson API credentials in `emotion_detector.py`

## Usage

Run the server: `python server.py`

Send POST request to `/emotionDetector` with JSON: `{"text": "Your text here"}`

## Project Structure

- `EmotionDetection/`: Package containing the emotion detector module
- `server.py`: Flask server
- `test_emotion_detector.py`: Unit tests

## Grading Criteria

Completed all tasks for peer review submission.