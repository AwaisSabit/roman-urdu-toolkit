"""Spell corrector for Roman Urdu words.

Levenshtein edit distance, implemented here in the standard library —
no dependency. Suggestions come from the vocabulary; only close matches
(distance 1 or 2) are suggested, so a word far from everything gets no
suggestion at all.
"""

import re

from romanurduforge.data.vocabulary import VOCABULARY

_WORD_RE = re.compile(r"[A-Za-z']+|[^A-Za-z']+")

# Very common English words. A word in this set is never "corrected" into
# a Roman Urdu word — "they" must not become "the". The vocabulary check
# runs first, so a word that is genuinely Roman Urdu ("do", "to", "is",
# "so", "no") still returns itself.
COMMON_ENGLISH = {
    "the", "they", "them", "he", "she", "it", "we", "you", "this", "that",
    "these", "those", "and", "are", "was", "were", "have", "has", "had",
    "will", "would", "can", "could", "should", "with", "from", "what",
    "when", "where", "why", "how", "who", "which", "not", "but", "very",
    "much", "more", "most", "good", "bad", "today", "tomorrow", "please",
    "thanks", "hello", "really", "just", "also", "then", "there", "here",
    "about", "into", "over", "under", "after", "before", "because",
    "people", "time", "day", "night", "morning", "school", "work", "home",
    "food", "water", "book", "friend", "family", "know", "think", "like",
    "want", "need", "come", "going", "get", "got", "make", "take", "see",
    "say", "said", "one", "two", "three", "all", "some", "any", "only",
    "out", "now", "too", "my", "your", "his", "her", "our", "their", "am",
    "be", "been", "being", "does", "did", "an", "in", "on", "at", "of",
    "for", "by", "as", "if", "no", "yes", "ok", "okay",
}


def levenshtein(a, b):
    """Edit distance between two words (insert, delete, substitute)."""
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            current.append(min(
                previous[j] + 1,      # deletion
                current[j - 1] + 1,   # insertion
                previous[j - 1] + cost,  # substitution
            ))
        previous = current
    return previous[-1]


def correct(word, n=3, max_distance=2):
    """Suggest up to n corrections for a word.

    Returns a list of (suggestion, distance), closest first. A word that
    is already correct returns itself with distance 0. A word with no
    close match returns an empty list.

    Two guards stop English words being "corrected" into Roman Urdu words:
    words shorter than 3 letters are never corrected (so "he" never becomes
    "de" or "hai"), and a suggestion must start with the same letter.
    """
    lowered = word.lower()
    if lowered in VOCABULARY:
        return [(lowered, 0)]
    if lowered in COMMON_ENGLISH:
        return []
    if len(lowered) < 3:
        return []
    scored = []
    for candidate in VOCABULARY:
        if candidate[0] != lowered[0]:
            continue
        distance = levenshtein(lowered, candidate)
        if distance <= max_distance:
            scored.append((candidate, distance))
    scored.sort(key=lambda item: (item[1], item[0]))
    return scored[:n]


def correct_text(text):
    """Correct each word in a sentence; unknown words pass through."""
    if not text:
        return text
    parts = []
    for token in _WORD_RE.findall(text):
        if token[0].isalpha():
            suggestions = correct(token, n=1)
            parts.append(suggestions[0][0] if suggestions else token)
        else:
            parts.append(token)
    return "".join(parts)
