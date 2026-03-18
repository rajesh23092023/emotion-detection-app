"""
Emotion Detection Server
"""

from flask import Flask, request, jsonify
from EmotionDetection.emotion_detector import emotion_predictor

app = Flask(__name__)

@app.route('/emotionDetector', methods=['POST'])
def emotion_detector():
    """
    Endpoint for emotion detection.
    """
    data = request.get_json()
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    result = emotion_predictor(text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
