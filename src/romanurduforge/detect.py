"""Language detector for Roman Urdu, English and mixed text.

Marker-word approach: count how many Roman Urdu marker words and how many
English marker words appear, then decide. Returns the label plus a
confidence between 0.0 and 1.0.
"""

import re

ROMAN_MARKERS = {
    "mujhe", "mera", "meri", "mere", "tum", "tumhara", "tumhari", "tumhare",
    "aap", "aapka", "hum", "hamara", "hamari", "kya", "kaun", "kis", "kab",
    "kahan", "kyun", "kaise", "kitna", "kitne", "hai", "hain", "tha", "thi",
    "nahi", "nahin", "bohat", "bohot", "acha", "achi", "ache",
    "ka", "ki", "ke", "se", "mein", "aur", "lekin", "magar", "agar", "jab",
    "bhi", "wala", "wali", "raha", "rahi", "rahe", "hoga", "chahiye",
    "khana", "peena", "jana", "aana", "karna", "bolna", "sunna", "dekhna",
    "ghar", "aaj", "kal", "abhi", "phir", "kabhi", "hamesha", "subah",
    "shaam", "raat", "din", "bhai", "behan", "ammi", "abbu", "dost", "yaar",
    "paani", "chai", "roti", "bhook", "neend", "khush", "dukh", "dard",
    "bura", "mushkil", "aasan", "jaldi", "thora", "zyada", "sab", "kuch",
    "koi", "bas", "sirf", "saath", "baghair", "andar", "bahar", "upar",
    "neeche", "aage", "peeche", "paas", "door", "idhar", "udhar",
}

ENGLISH_MARKERS = {
    "the", "and", "is", "are", "was", "were", "you", "your", "this", "that",
    "with", "for", "from", "have", "has", "had", "will", "would", "can",
    "could", "should", "what", "when", "where", "why", "how", "who", "which",
    "not", "but", "so", "very", "much", "more", "good", "bad", "today",
    "tomorrow", "please", "thanks", "hello", "really", "just", "also",
    "then", "there", "here", "about", "into", "over", "under", "after",
    "before", "because", "people", "time", "day", "night", "morning",
    "work", "home", "food", "water", "book", "friend", "family",
    "i", "me", "my", "we", "he", "him", "his", "she", "her", "they",
    "them", "their", "it", "its", "am", "homework", "tonight", "complete",
    "gym", "join", "wish", "luck", "exciting", "won", "ten", "runs", "by",
}

# "school" is deliberately NOT an English marker: it is a loanword used
# constantly in Roman Urdu ("main school ja raha hoon"). "to" is likewise
# not a Roman Urdu marker: English "to" is far more common than Roman "to".

_WORD_RE = re.compile(r"[A-Za-z']+")
_URDU_SCRIPT_RE = re.compile(r"[\u0600-\u06FF]")


def detect(text):
    """Detect the language of a text.

    Returns a dict: {"label": "roman_urdu" | "english" | "mixed",
    "confidence": 0.0-1.0, "roman_markers": n, "english_markers": n}.
    """
    if not text or not text.strip():
        return {"label": "english", "confidence": 0.0,
                "roman_markers": 0, "english_markers": 0}
    words = [w.lower() for w in _WORD_RE.findall(text)]
    roman = sum(1 for w in words if w in ROMAN_MARKERS)
    english = sum(1 for w in words if w in ENGLISH_MARKERS)
    total = roman + english
    if total == 0:
        # No markers at all: Urdu script text is Roman Urdu's script form,
        # otherwise fall back to English with zero confidence.
        if _URDU_SCRIPT_RE.search(text):
            return {"label": "roman_urdu", "confidence": 0.0,
                    "roman_markers": 0, "english_markers": 0}
        return {"label": "english", "confidence": 0.0,
                "roman_markers": 0, "english_markers": 0}
    confidence = max(roman, english) / total
    if roman > 0 and english > 0:
        label = "mixed"
    elif roman > 0:
        label = "roman_urdu"
    else:
        label = "english"
    return {"label": label, "confidence": round(confidence, 2),
            "roman_markers": roman, "english_markers": english}
