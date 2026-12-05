"""Code-mixing score for Roman Urdu text.

Returns the fraction of English words in a text, from 0.0 (pure Roman
Urdu) to 1.0 (pure English). This is a real metric used in Roman Urdu
research: Pakistani chat is rarely one language, it is a mix.
"""

import re

from romanurduforge.data.vocabulary import VOCABULARY

ENGLISH_WORDS = {
    "the", "and", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "can",
    "could", "should", "may", "might", "must", "shall", "you", "your",
    "yours", "he", "him", "his", "she", "her", "hers", "it", "its",
    "we", "us", "our", "ours", "they", "them", "their", "theirs",
    "this", "that", "these", "those", "what", "when", "where", "why",
    "how", "who", "whom", "which", "whose", "not", "no", "yes", "but",
    "so", "very", "much", "more", "most", "some", "any", "all", "only",
    "just", "also", "then", "there", "here", "about", "into", "over",
    "under", "after", "before", "because", "between", "through", "during",
    "good", "bad", "best", "great", "nice", "fine", "okay", "ok",
    "today", "tomorrow", "yesterday", "please", "thanks", "thank",
    "hello", "hi", "bye", "really", "actually", "always", "never",
    "sometimes", "often", "usually", "already", "still", "yet", "even",
    "well", "right", "wrong", "new", "old", "big", "small", "long",
    "short", "first", "last", "next", "other", "another", "same",
    "different", "important", "easy", "hard", "happy", "sad", "angry",
    "tired", "busy", "free", "ready", "sure", "true", "false",
    "people", "time", "day", "night", "morning", "evening", "week",
    "month", "year", "school", "college", "work", "job", "office",
    "home", "house", "room", "food", "water", "tea", "book", "pen",
    "phone", "computer", "car", "money", "friend", "family", "teacher",
    "student", "boy", "girl", "man", "woman", "child", "children",
    "know", "think", "like", "love", "want", "need", "come", "go",
    "going", "went", "get", "got", "make", "made", "take", "took",
    "see", "saw", "say", "said", "tell", "told", "give", "gave",
    "find", "found", "keep", "let", "put", "run", "walk", "talk",
    "listen", "read", "write", "learn", "study", "play", "eat", "drink",
    "sleep", "wake", "help", "try", "start", "finish", "open", "close",
    "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "hundred", "thousand", "am", "an", "a", "in", "on",
    "at", "to", "of", "for", "by", "as", "or", "if", "up", "down",
    "out", "off", "now", "too", "my", "me", "i",
    "table", "chair", "door", "window", "road", "city", "market", "shop",
    "hospital", "doctor", "exam", "question", "answer", "story", "song",
    "film", "game", "rain", "sun", "moon", "star", "sea", "river",
    "tree", "flower", "hand", "head", "eye", "ear", "nose", "heart",
    "red", "blue", "green", "black", "white", "yellow", "pink",
    "please", "sorry", "welcome", "morning", "afternoon", "evening",
    "today", "tomorrow", "yesterday", "week", "month", "year",
}

_WORD_RE = re.compile(r"[A-Za-z']+")


def code_mixing(text):
    """Return the fraction of English words in a text, 0.0 to 1.0.

    Words in the built-in English list count as English; words in the
    Roman Urdu vocabulary count as Roman Urdu; anything else is ignored.
    A word that appears in BOTH lists ("is", "the") is ambiguous and
    counts as neither. An empty text scores 0.0.
    """
    if not text:
        return 0.0
    words = [w.lower() for w in _WORD_RE.findall(text)]
    english = sum(1 for w in words if w in ENGLISH_WORDS and w not in VOCABULARY)
    roman = sum(1 for w in words if w in VOCABULARY and w not in ENGLISH_WORDS)
    total = english + roman
    if total == 0:
        return 0.0
    return round(english / total, 3)
