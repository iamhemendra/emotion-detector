"""A small, transparent lexicon-based emotion detection starter."""

import argparse
import json
import re
from typing import TypedDict


EMOTIONS = ("joy", "sadness", "anger", "fear", "disgust", "surprise", "neutral")

LEXICON = {
    "joy": ("happy", "joy", "delighted", "glad", "love", "wonderful", "pleased"),
    "sadness": (
        "sad",
        "unhappy",
        "depressed",
        "lonely",
        "heartbroken",
        "grief",
        "disappointed",
    ),
    "anger": ("angry", "mad", "furious", "annoyed", "hate", "irritated", "rage"),
    "fear": ("afraid", "scared", "fearful", "anxious", "worried", "terrified", "panic"),
    "disgust": ("disgusted", "disgusting", "gross", "nasty", "revolting", "sickening", "yuck"),
    "surprise": ("surprised", "astonished", "shocked", "unexpected", "wow", "unbelievable"),
}

RUSSELL_QUADRANTS = {
    "joy": "High valence / high arousal",
    "sadness": "Low valence / low arousal",
    "anger": "Low valence / high arousal",
    "fear": "Low valence / high arousal",
    "disgust": "Low valence / high arousal",
    "surprise": "High valence / high arousal",
    "neutral": "Low valence / low arousal",
}


class Prediction(TypedDict):
    emotion: str
    quadrant: str
    match_share: float
    matched_terms: list[str]


def detect_emotion(text: str) -> Prediction:
    """Choose an emotion by lexicon matches; this is not a trained model."""
    if not text.strip():
        raise ValueError("Text must not be empty.")

    normalized = text.casefold()
    counts: dict[str, int] = {}
    terms_by_emotion: dict[str, list[str]] = {}
    for emotion, terms in LEXICON.items():
        matches = []
        for term in terms:
            pattern = rf"(?<!\w){re.escape(term)}(?!\w)"
            matches.extend([term] * len(re.findall(pattern, normalized)))
        counts[emotion] = len(matches)
        terms_by_emotion[emotion] = matches

    total_matches = sum(counts.values())
    if total_matches == 0:
        emotion = "neutral"
        match_share = 0.0
    else:
        emotion = max(LEXICON, key=lambda label: counts[label])
        match_share = counts[emotion] / total_matches

    return {
        "emotion": emotion,
        "quadrant": RUSSELL_QUADRANTS[emotion],
        "match_share": match_share,
        "matched_terms": terms_by_emotion.get(emotion, []),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Classify text into one of seven starter emotion labels."
    )
    parser.add_argument("text", nargs="+", help="English text to classify")
    args = parser.parse_args()
    print(json.dumps(detect_emotion(" ".join(args.text)), indent=2))


if __name__ == "__main__":
    main()
