"""Text statistics and readability helpers for Roman Urdu text.

One dict with the word count, sentence count, average word length, the
Roman Urdu and English ratios, and the code-mixing score.
"""

from romanurduforge.detect import detect
from romanurduforge.mixing import code_mixing
from romanurduforge.tokenize import tokenize, tokenize_words


def stats(text):
    """Return a dict of statistics for a text.

    Keys: words, sentences, average_word_length, roman_urdu_ratio,
    english_ratio, code_mixing. Ratios are fractions of the words that
    carry a language marker; words with no marker count as neither.
    """
    if not text or not text.strip():
        return {"words": 0, "sentences": 0, "average_word_length": 0.0,
                "roman_urdu_ratio": 0.0, "english_ratio": 0.0,
                "code_mixing": 0.0}
    words = tokenize_words(text)
    sentences = tokenize(text)
    word_count = len(words)
    avg_length = round(
        sum(len(w) for w in words) / word_count, 2) if word_count else 0.0
    result = detect(text)
    markers = result["roman_markers"] + result["english_markers"]
    if markers:
        roman_ratio = round(result["roman_markers"] / markers, 3)
        english_ratio = round(result["english_markers"] / markers, 3)
    else:
        roman_ratio = 0.0
        english_ratio = 0.0
    return {"words": word_count, "sentences": len(sentences),
            "average_word_length": avg_length,
            "roman_urdu_ratio": roman_ratio,
            "english_ratio": english_ratio,
            "code_mixing": code_mixing(text)}
