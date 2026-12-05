"""Transliterators between Roman Urdu and Urdu script.

Word-level dictionary lookup first (exact for words in the vocabulary);
unknown words fall back to a rule-based character mapping. The fallback is
approximate — it cannot know Urdu spelling the way a dictionary can — and
the README says so plainly.
"""

import re

from romanurduforge.data.variants import VARIANTS
from romanurduforge.data.vocabulary import VOCABULARY

# Two-letter combinations first, then single letters. Order matters.
# "ai" is deliberately NOT a digraph: a -> ا and i -> ی handle it better
# ("aisa" -> ایسا, "awais" -> اویس). "aa" is special: آ at the start of a
# word, plain ا anywhere else ("naam" -> نام, not نآم).
_ROMAN_TO_URDU_DIGRAPHS = {
    "kh": "کھ", "gh": "غ", "ch": "چ", "sh": "ش", "th": "تھ",
    "ph": "پھ", "bh": "بھ", "dh": "دھ", "zh": "ژ", "ng": "ں",
    "ee": "ی", "oo": "و", "au": "و", "ou": "و",
}

_ROMAN_TO_URDU_LETTERS = {
    "a": "ا", "b": "ب", "c": "ک", "d": "د", "e": "ے", "f": "ف",
    "g": "گ", "h": "ہ", "i": "ی", "j": "ج", "k": "ک", "l": "ل",
    "m": "م", "n": "ن", "o": "و", "p": "پ", "q": "ق", "r": "ر",
    "s": "س", "t": "ت", "u": "و", "v": "و", "w": "و", "x": "کس",
    "y": "ی", "z": "ز",
}

_WORD_RE = re.compile(r"[A-Za-z']+|[^A-Za-z']+")


def _roman_word_to_urdu(word):
    """Convert one Roman word to Urdu script by character mapping."""
    lowered = word.lower()
    out = []
    i = 0
    while i < len(lowered):
        pair = lowered[i:i + 2]
        if pair == "aa":
            out.append("آ" if i == 0 else "ا")
            i += 2
        elif pair in _ROMAN_TO_URDU_DIGRAPHS:
            out.append(_ROMAN_TO_URDU_DIGRAPHS[pair])
            i += 2
        elif lowered[i] in _ROMAN_TO_URDU_LETTERS:
            out.append(_ROMAN_TO_URDU_LETTERS[lowered[i]])
            i += 1
        else:
            out.append(lowered[i])
            i += 1
    return "".join(out)


def to_urdu_word(word):
    """Convert one Roman Urdu word to Urdu script (dictionary first).

    Variant spellings are canonicalized first, so "main" reaches the same
    entry as "mein".
    """
    canonical = VARIANTS.get(word.lower(), word.lower())
    entry = VOCABULARY.get(canonical)
    if entry is not None:
        return entry[0]
    return _roman_word_to_urdu(word)


def to_urdu(text):
    """Convert Roman Urdu text to Urdu script, keeping punctuation."""
    if not text:
        return text
    parts = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha():
            parts.append(to_urdu_word(token))
        else:
            parts.append(token)
    return "".join(parts)
