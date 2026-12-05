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

# Urdu script characters back to Roman letters. "و" becomes "o" (the
# dictionary lookup handles known words exactly, so this only affects
# unknown words). "ھ" (do-chashmi he) becomes "h", so "کھ" reads back as "kh".
_URDU_TO_ROMAN = {
    "ا": "a", "آ": "aa", "ب": "b", "پ": "p", "ت": "t", "ٹ": "t",
    "ث": "s", "ج": "j", "چ": "ch", "ح": "h", "خ": "kh", "د": "d",
    "ڈ": "d", "ذ": "z", "ر": "r", "ڑ": "r", "ز": "z", "ژ": "zh",
    "س": "s", "ش": "sh", "ص": "s", "ض": "z", "ط": "t", "ظ": "z",
    "ع": "a", "غ": "gh", "ف": "f", "ق": "q", "ک": "k", "گ": "g",
    "ل": "l", "م": "m", "ن": "n", "ں": "n", "و": "o", "ہ": "h",
    "ھ": "h", "ء": "", "ی": "i", "ے": "e", "ؤ": "o", "ئ": "i",
}

# Only characters in this map count as Urdu letters for tokenizing, so
# Arabic-block punctuation such as "؟" (question mark) and "۔" (full stop)
# stays separate from the word next to it.
_URDU_WORD_RE = re.compile(
    "[" + "".join(_URDU_TO_ROMAN.keys()) + "]+|[^" + "".join(_URDU_TO_ROMAN.keys()) + "]+"
)


def _build_reverse_vocabulary():
    """Urdu script -> canonical Roman spelling, first entry wins.

    A few Urdu words spell two Roman words the same way ("اس" is both "is"
    and "us", "کیا" is both "kya" and "kiya"); the first, most common
    spelling wins.
    """
    reverse = {}
    for canonical, (urdu, _english, _variants) in VOCABULARY.items():
        reverse.setdefault(urdu, canonical)
    return reverse


_REVERSE_VOCABULARY = _build_reverse_vocabulary()


def _urdu_word_to_roman(word):
    """Convert one Urdu script word to Roman letters by character mapping."""
    return "".join(_URDU_TO_ROMAN.get(ch, ch) for ch in word)


def to_roman_word(word):
    """Convert one Urdu script word back to Roman Urdu (dictionary first)."""
    canonical = _REVERSE_VOCABULARY.get(word)
    if canonical is not None:
        return canonical
    return _urdu_word_to_roman(word)


def to_roman(text):
    """Convert Urdu script text back to Roman Urdu, keeping punctuation."""
    if not text:
        return text
    parts = []
    for token in _URDU_WORD_RE.findall(text):
        if token and "\u0600" <= token[0] <= "\u06FF":
            parts.append(to_roman_word(token))
        else:
            parts.append(token)
    return "".join(parts)


def roundtrip(text):
    """Transliterate Roman -> Urdu -> Roman and measure what survives.

    Returns a dict with the text that came back, how many words came back
    identical, the total word count, and the recovery rate. This is a real
    quality measure for the two transliterators: dictionary words should
    survive, unknown words often do not.
    """
    if not text:
        return {"back": "", "recovered": 0, "total": 0, "rate": 0.0}
    urdu = to_urdu(text)
    back = to_roman(urdu)
    original_words = [w.lower() for w in _WORD_RE.findall(text) if w[0].isalpha()]
    back_words = [w.lower() for w in _WORD_RE.findall(back) if w[0].isalpha()]
    total = len(original_words)
    recovered = sum(1 for a, b in zip(original_words, back_words) if a == b)
    rate = recovered / total if total else 0.0
    return {"back": back, "recovered": recovered, "total": total,
            "rate": round(rate, 3), "urdu": urdu}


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
