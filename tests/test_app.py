import unittest

from app import EMOTIONS, RUSSELL_QUADRANTS, detect_emotion


class DetectEmotionTests(unittest.TestCase):
    def test_recognizes_each_supported_emotion(self):
        examples = {
            "I am delighted": "joy",
            "I feel lonely": "sadness",
            "I am furious": "anger",
            "I am terrified": "fear",
            "That is disgusting": "disgust",
            "I am astonished": "surprise",
            "The meeting is at noon": "neutral",
        }

        for text, expected in examples.items():
            with self.subTest(text=text):
                self.assertEqual(detect_emotion(text)["emotion"], expected)

    def test_returns_quadrant_and_match_details(self):
        result = detect_emotion("I am happy and delighted")

        self.assertEqual(result["emotion"], "joy")
        self.assertEqual(result["quadrant"], RUSSELL_QUADRANTS["joy"])
        self.assertEqual(result["matched_terms"], ["happy", "delighted"])
        self.assertEqual(result["match_share"], 1.0)

    def test_neutral_text_has_no_match_share(self):
        result = detect_emotion("A plain sentence without emotion words")

        self.assertEqual(result["emotion"], "neutral")
        self.assertEqual(result["match_share"], 0.0)

    def test_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            detect_emotion("  ")

    def test_has_seven_emotion_labels_and_quadrant_mappings(self):
        self.assertEqual(len(EMOTIONS), 7)
        self.assertEqual(set(RUSSELL_QUADRANTS), set(EMOTIONS))


if __name__ == "__main__":
    unittest.main()
