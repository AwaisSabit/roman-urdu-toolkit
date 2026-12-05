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


ABBREVIATIONS = {
    "lol": "laughing out loud",
    "lmao": "laughing my head off",
    "rofl": "rolling on the floor laughing",
    "btw": "by the way",
    "omg": "oh my god",
    "omgg": "oh my god",
    "brb": "be right back",
    "thx": "thanks",
    "thanx": "thanks",
    "ty": "thank you",
    "yw": "you are welcome",
    "np": "no problem",
    "idk": "I do not know",
    "idc": "I do not care",
    "tbh": "to be honest",
    "nvm": "never mind",
    "imo": "in my opinion",
    "imho": "in my humble opinion",
    "fyi": "for your information",
    "asap": "as soon as possible",
    "omw": "on my way",
    "gtg": "got to go",
    "g2g": "got to go",
    "ttyl": "talk to you later",
    "bbl": "be back later",
    "irl": "in real life",
    "jk": "just kidding",
    "ngl": "not going to lie",
    "smh": "shaking my head",
    "wth": "what the hell",
    "wtf": "what the hell",
    "plz": "please",
    "pls": "please",
}

_EXTRA_PUNCT_RE = re.compile(r"([!?.,])\1{2,}")
_REPEATED_LETTERS_RE = re.compile(r"([A-Za-z])\1{3,}")


def clean_chat(text):
    """Clean messy chat text.

    Expands common abbreviations, normalizes Roman Urdu spellings, collapses
    repeated characters, and strips extra punctuation — while keeping the
    meaning of the message.
    """
    if not text:
        return text
    # Expand abbreviations first (word by word, case-insensitive).
    words = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha() and token.lower() in ABBREVIATIONS:
            words.append(ABBREVIATIONS[token.lower()])
        else:
            words.append(token)
    cleaned = "".join(words)
    # Collapse runs of 4+ of the same letter to 2 (soooo -> soo, then normalize).
    cleaned = _REPEATED_LETTERS_RE.sub(r"\1\1", cleaned)
    # Collapse 3+ repeated punctuation marks to one (!!! -> !).
    cleaned = _EXTRA_PUNCT_RE.sub(r"\1", cleaned)
    # Normalize the Roman Urdu spellings.
    return normalize(cleaned)
