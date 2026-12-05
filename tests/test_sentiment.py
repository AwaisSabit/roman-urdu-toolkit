"""Tests for the rule-based sentiment scorer."""

from romanurduforge.sentiment import sentiment


def test_sentiment_positive():
    result = sentiment("mujhe ye khana bohat acha laga, shukriya dost")
    assert result["label"] == "positive"
    assert result["score"] > 0


def test_sentiment_negative():
    result = sentiment("ye bohat bura hai, mujhe gussa aa raha hai")
    assert result["label"] == "negative"
    assert result["score"] < 0


def test_sentiment_negation_flips_positive():
    # "nahi acha" is negative, not positive.
    result = sentiment("ye khana nahi acha hai")
    assert result["label"] == "negative"


def test_sentiment_neutral():
    result = sentiment("aaj barish ho rahi hai, main ghar ja raha hoon")
    assert result["label"] == "neutral"
    assert result["score"] == 0.0


def test_sentiment_empty_text():
    result = sentiment("")
    assert result["label"] == "neutral"
    assert result["score"] == 0.0


def test_sentiment_counts_words():
    result = sentiment("khushi khushi khushi")
    assert result["positive"] == 3
    assert result["score"] == 1.0
