"""RomanUrduForge — a pure Python toolkit for Roman Urdu text.

Normalize messy chat spellings, transliterate between Roman Urdu and Urdu
script, correct spelling, translate word by word, score sentiment, and
measure how much English is mixed into the text. Standard library only.
"""

__version__ = "1.0.0"

from romanurduforge.normalize import normalize, clean_chat
from romanurduforge.detect import detect
from romanurduforge.tokenize import tokenize, tokenize_words
from romanurduforge.transliterate import to_urdu, to_roman, roundtrip
from romanurduforge.correct import correct, correct_text, levenshtein
from romanurduforge.phonetic import phonetic, sounds_like
from romanurduforge.translate import translate_word, translate
from romanurduforge.sentiment import sentiment
from romanurduforge.mixing import code_mixing
from romanurduforge.stopwords import remove_stopwords, STOPWORDS
from romanurduforge.keywords import keywords
from romanurduforge.stats import stats
from romanurduforge.batch import process_file

__all__ = [
    "__version__",
    "normalize",
    "clean_chat",
    "detect",
    "tokenize",
    "tokenize_words",
    "to_urdu",
    "to_roman",
    "roundtrip",
    "correct",
    "correct_text",
    "levenshtein",
    "phonetic",
    "sounds_like",
    "translate_word",
    "translate",
    "sentiment",
    "code_mixing",
    "remove_stopwords",
    "STOPWORDS",
    "keywords",
    "stats",
    "process_file",
]
