"""Analyse the sentiment of Roman Urdu reviews with RomanUrduForge.

Run from the project root:
    PYTHONPATH=src .venv/bin/python examples/analyse_reviews.py
"""

from romanurduforge import detect, keywords, sentiment
from romanurduforge.data.demo import DEMO_REVIEWS

for review in DEMO_REVIEWS:
    result = sentiment(review)
    language = detect(review)["label"]
    print(f"Review : {review}")
    print(f"  sentiment: {result['label']} ({result['score']}) | "
          f"language: {language}")
print()

all_text = " ".join(DEMO_REVIEWS)
print("Top keywords across all reviews:", keywords(all_text, n=5))
