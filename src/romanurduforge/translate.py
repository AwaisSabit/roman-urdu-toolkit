"""Bilingual dictionary and word-by-word translator.

The vocabulary already carries the English meaning of every word, so this
module turns it into a dictionary lookup: Roman Urdu word -> English
meaning. Variant spellings are canonicalized first, so "mujhay" finds the
same entry as "mujhe".
"""

from romanurduforge.data.variants import VARIANTS
from romanurduforge.data.vocabulary import VOCABULARY


def translate_word(word):
    """Return the English meaning of one Roman Urdu word, or None.

    Returns a dict: {"roman": ..., "urdu": ..., "english": ...}.
    """
    lowered = word.lower()
    canonical = VARIANTS.get(lowered, lowered)
    entry = VOCABULARY.get(canonical)
    if entry is None:
        return None
    urdu, english, _variants = entry
    return {"roman": canonical, "urdu": urdu, "english": english}


def lookup(word):
    """Alias for translate_word, for dictionary-style use."""
    return translate_word(word)


def is_known(word):
    """True when a word (or one of its variants) is in the vocabulary."""
    lowered = word.lower()
    canonical = VARIANTS.get(lowered, lowered)
    return canonical in VOCABULARY
