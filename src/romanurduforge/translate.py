"""Bilingual dictionary and word-by-word translator.

The vocabulary already carries the English meaning of every word, so this
module turns it into a dictionary lookup: Roman Urdu word -> English
meaning. Variant spellings are canonicalized first, so "mujhay" finds the
same entry as "mujhe".
"""

import re

from romanurduforge.data.variants import VARIANTS
from romanurduforge.data.vocabulary import VOCABULARY

_WORD_RE = re.compile(r"[A-Za-z']+|[^A-Za-z']+")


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


def translate(text):
    """Give a word-by-word English gloss of a Roman Urdu sentence.

    Known words are replaced by their English meaning; unknown words pass
    through unchanged and are listed separately. This is a gloss, not a
    fluent translation — "mujhe khana chahiye" becomes "me / to me to
    eat / food need / should", which tells a reader what each word means
    but does not read like English.

    Returns a dict: {"gloss": ..., "unknown": [...]}.
    """
    if not text:
        return {"gloss": "", "unknown": []}
    gloss_parts = []
    unknown = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha():
            entry = translate_word(token)
            if entry is not None:
                # The first meaning only, so the gloss stays readable:
                # "me to eat need" rather than "me / to me to eat / food".
                gloss_parts.append(entry["english"].split("/")[0].strip())
            else:
                gloss_parts.append(token)
                unknown.append(token)
        else:
            gloss_parts.append(token)
    return {"gloss": "".join(gloss_parts), "unknown": unknown}
