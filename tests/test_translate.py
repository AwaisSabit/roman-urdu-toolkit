"""Tests for the bilingual dictionary and the sentence translator."""

from romanurduforge.translate import is_known, translate, translate_word


def test_translate_word_known():
    entry = translate_word("mujhe")
    assert entry["english"] == "me / to me"
    assert entry["urdu"] == "مجھے"


def test_translate_word_variant():
    # A variant spelling finds the same entry as the canonical word.
    assert translate_word("mujhay") == translate_word("mujhe")


def test_translate_word_unknown():
    assert translate_word("awais") is None
    assert translate_word("zzzz") is None


def test_is_known():
    assert is_known("khana") is True
    assert is_known("mujhay") is True
    assert is_known("zzzz") is False


def test_translate_sentence_gloss():
    result = translate("mujhe khana chahiye")
    assert result["gloss"] == "me to eat need"
    assert result["unknown"] == []


def test_translate_lists_unknown_words():
    result = translate("mera naam awais hai")
    assert "awais" in result["unknown"]
    assert "awais" in result["gloss"]


def test_translate_empty_text():
    assert translate("") == {"gloss": "", "unknown": []}
