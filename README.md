# Emotion Detector

Starter Python CLI for assigning English text to one of seven emotion labels and an approximate Russell circumplex quadrant.

**This project is a transparent keyword-matching baseline, not a trained model.** It includes no model weights, and its predictions or quadrant assignments have not been scientifically validated. A missing keyword, negation, sarcasm, context, or mixed emotions can produce a misleading result. The reported `match_share` is a share of lexicon matches, not a probability or calibrated confidence.

## Emotion labels

The starter recognizes joy, sadness, anger, fear, disgust, surprise, and neutral. It uses a small editable keyword list in `app.py`. Surprise is assigned to high valence / high arousal and neutral to low valence / low arousal as simple conventions; real valence can depend on context, and neutral is near the circumplex center.

## Requirements

- Python 3.10 or later
- No third-party packages

## Run

```shell
python app.py "I feel happy and excited"
```

The command prints JSON with an emotion, approximate quadrant, matched terms, and `match_share`.

## Test

```shell
python -m unittest discover -s tests -v
```

## Extend

Add or adjust English terms in `LEXICON` and review `RUSSELL_QUADRANTS` in `app.py`. For a production system, evaluate on an appropriate, labeled dataset and report class-specific performance and limitations before making accuracy claims.
