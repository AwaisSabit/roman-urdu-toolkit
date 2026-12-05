"""Text normalizer for Roman Urdu.

Replaces spelling variants with their canonical form, lowercases the text,
and collapses repeated letters beyond two. Only words in the variants map
are ever rewritten, so English words are never touched — "he" stays "he"
and "they" stays "they".
"""

import re

from romanurduforge.data.variants import VARIANTS

_WORD_RE = re.compile(r"[A-Za-z']+|[^A-Za-z']+")
_REPEATED_RE = re.compile(r"(.)\1{2,}")


def _collapse_repeats(word):
    """Collapse any run of the same letter to at most two: bohatttt -> bohatt."""
    return _REPEATED_RE.sub(r"\1\1", word)


def normalize_word(word):
    """Normalize one word: collapse repeats, then look it up in the map."""
    lowered = word.lower()
    collapsed = _collapse_repeats(lowered)
    return VARIANTS.get(collapsed, VARIANTS.get(lowered, lowered))


def normalize(text):
    """Normalize a whole text, keeping punctuation and spacing intact."""
    if not text:
        return text
    parts = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha():
            parts.append(normalize_word(token))
        else:
            parts.append(token)
    return "".join(parts)
