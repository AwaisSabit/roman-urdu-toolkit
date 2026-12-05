"""Tests for the normalizer and the chat cleaner."""

from romanurduforge.normalize import clean_chat, normalize


def test_normalize_replaces_variants():
    assert normalize("mujhay bohat bhook lagi hai") == "mujhe bohat bhook lagi hai"


def test_normalize_collapses_repeated_letters():
    assert normalize("bohatttt khushii") == "bohat khushi"
    assert normalize("achhaaa khana") == "acha khana"


def test_normalize_lowercases():
    assert normalize("Mujhay BOHOT bhook hai") == "mujhe bohat bhook hai"


def test_normalize_keeps_punctuation():
    assert normalize("salam, kya haal hai?") == "salam, kya haal hai?"


def test_normalize_never_changes_english_words():
    # The Rusent bug: "he" became "hai". It must never happen here.
    assert normalize("he said they are coming") == "he said they are coming"
    assert normalize("the book is good") == "the book is good"
    assert normalize("no problem, bad day") == "no problem, bad day"
    assert normalize("say it again") == "say it again"


def test_normalize_empty_text():
    assert normalize("") == ""


def test_clean_chat_expands_abbreviations():
    assert clean_chat("omg mujhay khushi hai lol") == (
        "oh my god mujhe khushi hai laughing out loud")


def test_clean_chat_collapses_punctuation():
    assert clean_chat("bohat acha tha!!!!") == "bohat acha tha!"
    assert clean_chat("kya???") == "kya?"


def test_clean_chat_keeps_meaning():
    assert clean_chat("brb, thx btw kal miltay hain") == (
        "be right back, thanks by the way kal miltay hain")
