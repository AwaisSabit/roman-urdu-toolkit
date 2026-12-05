"""Tokenizer for Roman Urdu sentences.

Splits text into sentences and words, handling Roman Urdu punctuation
(full stops, commas, question marks, exclamation marks, the Urdu full
stop "۔") and mixed scripts — a sentence may contain Urdu script words
as well as Roman ones.
"""

import re

_SENTENCE_END_RE = re.compile(r"(?<=[.!?۔])\s+")
_WORD_RE = re.compile(r"[A-Za-z']+|[\u0600-\u06FF]+")


def tokenize(text):
    """Split text into a list of sentences (strings, stripped)."""
    if not text or not text.strip():
        return []
    sentences = [s.strip() for s in _SENTENCE_END_RE.split(text.strip())]
    return [s for s in sentences if s]


def tokenize_words(text):
    """Split text into a flat list of words (Roman and Urdu script)."""
    if not text:
        return []
    return _WORD_RE.findall(text)


def tokenize_sentences_words(text):
    """Split text into a list of sentences, each a list of words."""
    return [tokenize_words(sentence) for sentence in tokenize(text)]
