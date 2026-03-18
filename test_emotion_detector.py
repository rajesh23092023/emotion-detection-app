import unittest
from EmotionDetection.emotion_detector import emotion_predictor

class TestEmotionDetector(unittest.TestCase):
    def test_emotion_predictor(self):
        # Test with a sample text
        result = emotion_predictor("I am so happy today!")
        self.assertIsInstance(result, dict)
        self.assertIn('dominant_emotion', result)
        self.assertIn('joy', result)

if __name__ == '__main__':
    unittest.main()