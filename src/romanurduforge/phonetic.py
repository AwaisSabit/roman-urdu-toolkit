"""Phonetic key for Roman Urdu words.

Maps a word to a sound key, so words that sound the same share a key even
when they are spelled differently: "phir" and "fir" sound the same,
"shukriya" and "sukriya" sound the same. Used for fuzzy matching when
exact spelling fails.
"""

import re

_REPEATED_RE = re.compile(r"(.)\1+")

# Sound-alike letter groups, applied in order (longest first).
_SOUND_MAP = [
    ("ph", "f"), ("kh", "k"), ("gh", "g"), ("ch", "c"), ("sh", "s"),
    ("th", "t"), ("bh", "b"), ("dh", "d"), ("zh", "j"), ("q", "k"),
    ("x", "ks"), ("w", "v"),
]


def phonetic(word):
    """Return the sound key for a word.

    Steps: lowercase, collapse doubled letters, map sound-alike groups to
    one code, then drop the vowels except the first letter (a Soundex-style
    trick, so "khana" and "khaana" end up the same).
    """
    if not word:
        return ""
    lowered = word.lower().strip()
    collapsed = _REPEATED_RE.sub(r"\1", lowered)
    for source, target in _SOUND_MAP:
        collapsed = collapsed.replace(source, target)
    if not collapsed:
        return ""
    # Keep the first letter, drop the remaining vowels.
    first = collapsed[0]
    rest = "".join(ch for ch in collapsed[1:] if ch not in "aeiou")
    key = first + rest
    # A word-final "y" is a vowel sound in Roman Urdu ("mujhay" sounds
    # like "mujhe"), so drop it too.
    if len(key) > 1 and key.endswith("y"):
        key = key[:-1]
    return key


def sounds_like(a, b):
    """True when two words sound the same (share a phonetic key)."""
    if not a or not b:
        return False
    return phonetic(a) == phonetic(b)
