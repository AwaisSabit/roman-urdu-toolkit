"""Tests for the spell corrector."""

from romanurduforge.correct import correct, correct_text, levenshtein


def test_levenshtein():
    assert levenshtein("khana", "khana") == 0
    assert levenshtein("khana", "khanaa") == 1
    assert levenshtein("mujhe", "mujhee") == 1
    assert levenshtein("", "khana") == 5


def test_correct_finds_close_word():
    assert correct("mujhee") == [("mujhe", 1)]
    assert correct("bohaat")[0] == ("bohat", 1)


def test_correct_returns_top_three():
    suggestions = correct("achha")
    assert suggestions[0] == ("acha", 1)
    assert len(suggestions) <= 3


def test_correct_known_word_returns_itself():
    assert correct("khana") == [("khana", 0)]


def test_correct_far_word_returns_nothing():
    assert correct("zzzzqq") == []


def test_correct_never_corrects_english_words():
    # "he" must not become "hai" and "they" must not become "the".
    assert correct("he") == []
    assert correct("they") == []
    assert correct("book") == []


def test_correct_text_corrects_sentence():
    assert correct_text("mujhee bohat bhook lagi he") == (
        "mujhe bohat bhook lagi he")


def test_correct_text_leaves_english_alone():
    assert correct_text("they are coming today") == "they are coming today"
