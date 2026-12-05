"""Keyword extractor for Roman Urdu text.

Counts word frequencies after stopword removal and returns the most
frequent meaningful words with their counts.
"""

from collections import Counter

from romanurduforge.stopwords import STOPWORDS
from romanurduforge.tokenize import tokenize_words


def keywords(text, n=5):
    """Return the top n keywords as a list of (word, count) pairs.

    Words are lowercased, stopwords are removed, and ties are broken
    alphabetically so the result is stable.
    """
    if not text:
        return []
    words = [w.lower() for w in tokenize_words(text)]
    meaningful = [w for w in words if w not in STOPWORDS and w.isalpha()]
    counts = Counter(meaningful)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]
