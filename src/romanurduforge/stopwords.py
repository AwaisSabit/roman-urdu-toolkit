"""Stopwords for Roman Urdu text.

About 80 common function words — postpositions, pronouns, auxiliaries and
fillers that carry little meaning on their own. Removing them leaves the
content words behind, which is what keyword extraction and search want.
"""

import re

STOPWORDS = {
    "ka", "ki", "ke", "se", "mein", "aur", "ya", "lekin", "magar",
    "agar", "jab", "to", "bhi", "nahi", "nahin", "hai", "hain", "tha",
    "thi", "the", "ho", "hoga", "raha", "rahi", "rahe", "wala", "wali",
    "bohat", "bohot", "zyada", "kam", "thora", "thori", "sab", "kuch",
    "koi", "kisi", "sabse", "bas", "sirf", "saath", "baghair", "andar",
    "bahar", "upar", "neeche", "aage", "peeche", "paas", "door", "idhar",
    "udhar", "shayad", "zaroor", "bilkul", "achanak", "aksar", "hamesha",
    "kabhi", "phir", "abhi", "ab", "ye", "yeh", "wo", "woh", "is", "us",
    "kya", "kaun", "kis", "kab", "kahan", "kyun", "kaise", "kitna",
    "kitne", "mera", "meri", "mere", "tum", "tumhara", "tumhari",
    "tumhare", "aap", "aapka", "hum", "hamara", "hamari", "mujhe",
    "jo", "na", "hoon",
}

_WORD_RE = re.compile(r"[A-Za-z']+|[^A-Za-z']+")


def remove_stopwords(text):
    """Remove stopwords from a text, keeping punctuation and spacing."""
    if not text:
        return text
    parts = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha() and token.lower() in STOPWORDS:
            continue
        parts.append(token)
    # Collapse the double spaces left behind by removed words, and drop
    # a space that ends up in front of punctuation.
    cleaned = "".join(parts)
    cleaned = re.sub(r" {2,}", " ", cleaned)
    cleaned = re.sub(r" ([,.!?])", r"\1", cleaned)
    return cleaned.strip()
