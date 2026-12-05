"""Tests for text statistics, code mixing, keywords and stopwords."""

from romanurduforge.keywords import keywords
from romanurduforge.mixing import code_mixing
from romanurduforge.stats import stats
from romanurduforge.stopwords import remove_stopwords


def test_stats_counts_words_and_sentences():
    result = stats("mujhe khana chahiye. kya tum aa rahe ho?")
    assert result["words"] == 8
    assert result["sentences"] == 2


def test_stats_ratios_for_pure_roman_urdu():
    result = stats("mujhe khana chahiye, bohat bhook lagi hai")
    assert result["roman_urdu_ratio"] == 1.0
    assert result["english_ratio"] == 0.0
    assert result["code_mixing"] == 0.0


def test_stats_empty_text():
    result = stats("")
    assert result["words"] == 0
    assert result["sentences"] == 0
    assert result["average_word_length"] == 0.0


def test_code_mixing_pure_roman_urdu():
    assert code_mixing("mujhe khana chahiye, bohat bhook lagi hai") == 0.0


def test_code_mixing_pure_english():
    assert code_mixing("The book is on the table and it is very good") == 1.0


def test_code_mixing_mixed_text():
    score = code_mixing("mujhe ye book chahiye, it is very good")
    assert 0.0 < score < 1.0


def test_keywords_top_word():
    result = keywords("mujhe khana bohat pasand hai, khana acha hai", n=3)
    assert result[0] == ("khana", 2)


def test_keywords_ignores_stopwords():
    result = keywords("mujhe khana chahiye, bohat bhook lagi hai", n=5)
    words = [word for word, _count in result]
    assert "mujhe" not in words
    assert "khana" in words


def test_remove_stopwords():
    assert remove_stopwords("mujhe khana chahiye") == "khana chahiye"
    assert remove_stopwords("kya tum kal aa rahe ho?") == "kal aa?"
