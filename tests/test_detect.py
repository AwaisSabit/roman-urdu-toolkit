"""Tests for the language detector."""

from romanurduforge.detect import detect


def test_detect_roman_urdu():
    result = detect("mujhe khana chahiye, bohat bhook lagi hai")
    assert result["label"] == "roman_urdu"
    assert result["confidence"] == 1.0


def test_detect_english():
    result = detect("The book is on the table and it is very good")
    assert result["label"] == "english"
    assert result["confidence"] == 1.0


def test_detect_mixed():
    result = detect("mujhe ye book chahiye, it is very good")
    assert result["label"] == "mixed"
    assert result["roman_markers"] > 0
    assert result["english_markers"] > 0


def test_detect_greeting():
    assert detect("salam, kya haal hai?")["label"] == "roman_urdu"


def test_detect_empty_text():
    result = detect("")
    assert result["label"] == "english"
    assert result["confidence"] == 0.0


def test_detect_urdu_script_text():
    result = detect("مجھے کھانا چاہیے")
    assert result["label"] == "roman_urdu"
