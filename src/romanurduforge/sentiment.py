"""Rule-based sentiment scorer for Roman Urdu text.

Lexicon-based, not machine learning — the Rusent project already does the
ML version. Positive and negative word lists, a score of
(positive - negative) / scored words, and simple negation handling:
"nahi acha" flips "acha" from positive to negative.
"""

import re

POSITIVE_WORDS = {
    "acha", "achi", "ache", "khush", "khushi", "khushiyaan", "pyaar",
    "mohabbat", "sundar", "khoobsurat", "khubsurat", "aasan", "mazboot",
    "hoshiyar", "khaas", "saaf", "naram", "theek", "shukriya", "meherbani",
    "mubarak", "hasna", "hans", "hansta", "maza", "mazaa", "mazay",
    "behtareen", "behtreen", "zabardast", "lajawab", "kamaal", "shandar",
    "badhiya", "best", "aala", "umda", "khoob", "khub", "dilchasp",
    "pasand", "pasandeeda", "muskurahat", "muskurana", "jeet", "kamyaab",
    "kamyaabi", "taraqqi", "izzat", "pyaara", "pyari", "pyara", "dost",
    "yaar", "sacha", "sachi", "wafa", "aman", "sukoon", "chain", "rahat",
    "aaram", "sehat", "tandrust", "taqat", "himmat", "umeed", "khwab",
    "dua", "barkat", "rehmat", "salam", "adaab", "eid", "jumma",
    "khushgawar", "dilchaspi", "umeedwaar", "naik", "achai", "bhalai",
    "mohsin", "dostana", "mehman", "nawazi", "mehmannawazi", "tohfa",
    "inaam", "tareef", "wah", "shabash", "zindabad", "jeet", "fatah",
    "kamiyabi", "behtari", "safalta", "khair", "barkat", "noor", "roshni",
    "umeed", "khushhaal", "khushhaali", "sukoon", "sakoon", "aman",
}

NEGATIVE_WORDS = {
    "bura", "buri", "dukh", "dard", "gussa", "nafrat", "dar", "khauf",
    "thaka", "thaki", "bhook", "pyaas", "beemar", "ajeeb", "mushkil",
    "ganda", "sakht", "kamzor", "ghareeb", "bewaqoof", "pagal", "mout",
    "der", "rona", "ro", "rota", "bhoolna", "bhool", "marna", "afsos",
    "naraz", "narazgi", "pareshan", "pareshani", "takleef", "museebat",
    "nuqsan", "zaya", "barbaad", "kharab", "ghalat", "jhuta", "jhuti",
    "jhuth", "dhoka", "fareb", "bewafai", "hasad", "lalach", "zid",
    "behuda", "fazool", "bekaar", "thak", "thakan", "zakham", "bemaari",
    "bukhaar", "khansi", "zukaam", "ulti", "dast", "toofan", "andhera",
    "tanhai", "akela", "akeli", "gum", "khoya", "khoi", "galti",
    "ghalti", "sharam", "sharminda", "ruswa", "zillat", "ghurbat",
    "mehngai", "bechaini", "ghabrahat", "fikr", "tension", "stress",
    "depression", "bhuk", "pyas", "rona", "rula", "rulana", "dhamki",
    "dushman", "nafrat", "gandi", "ganday", "chori", "loot", "haraam",
    "zalim", "zulm", "sitam", "bebas", "majboor", "laachar", "thak",
    "haar", "hari", "nakami", "nakam", "shikast", "gum", "mayus",
    "mayusi", "udasi", "udaas", "rota", "aansoo", "aansu", "dard",
    "takleef", "azab", "aafat", "bala", "pareshani", "mushkil",
}

NEGATIONS = {"nahi", "nahin", "na", "mat", "kabhi"}

_WORD_RE = re.compile(r"[A-Za-z']+")


def sentiment(text):
    """Score the sentiment of a Roman Urdu text.

    Returns a dict: {"label": "positive" | "negative" | "neutral",
    "score": -1.0 to 1.0, "positive": n, "negative": n}.
    A negation word ("nahi", "na", "mat") within two words before a
    positive word flips it to negative.
    """
    if not text:
        return {"label": "neutral", "score": 0.0, "positive": 0, "negative": 0}
    words = [w.lower() for w in _WORD_RE.findall(text)]
    positive = 0
    negative = 0
    for i, word in enumerate(words):
        if word in POSITIVE_WORDS:
            # Negation in the two words before flips the polarity.
            window = words[max(0, i - 2):i]
            if any(w in NEGATIONS for w in window):
                negative += 1
            else:
                positive += 1
        elif word in NEGATIVE_WORDS:
            window = words[max(0, i - 2):i]
            if any(w in NEGATIONS for w in window):
                positive += 1
            else:
                negative += 1
    scored = positive + negative
    score = (positive - negative) / scored if scored else 0.0
    if score > 0:
        label = "positive"
    elif score < 0:
        label = "negative"
    else:
        label = "neutral"
    return {"label": label, "score": round(score, 2),
            "positive": positive, "negative": negative}
