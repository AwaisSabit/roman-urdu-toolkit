"""Tests for the phonetic key."""

from romanurduforge.phonetic import phonetic, sounds_like


def test_phonetic_same_sound_same_key():
    assert phonetic("phir") == phonetic("fir")
    assert phonetic("khana") == phonetic("khaana")
    assert phonetic("shukriya") == phonetic("sukriya")


def test_sounds_like_required_pairs():
    assert sounds_like("phir", "fir") is True
    assert sounds_like("acha", "acha") is True
    assert sounds_like("khana", "khana") is True
    assert sounds_like("shukriya", "sukriya") is True
    assert sounds_like("mujhe", "mujhay") is True
    assert sounds_like("bohat", "bohot") is True


def test_sounds_like_different_words():
    assert sounds_like("khana", "pina") is False
    assert sounds_like("ghar", "khana") is False


def test_phonetic_empty_word():
    assert phonetic("") == ""
    assert sounds_like("", "khana") is False
