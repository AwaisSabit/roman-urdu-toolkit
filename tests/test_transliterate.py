"""Tests for the two transliterators and the round trip."""

from romanurduforge.transliterate import roundtrip, to_roman, to_urdu


def test_to_urdu_dictionary_words():
    assert to_urdu("mujhe khana chahiye") == "مجھے کھانا چاہیے"
    assert to_urdu("salam, kya haal hai?") == "سلام, کیا حال ہے?"


def test_to_urdu_variant_spellings():
    # Variants reach the same dictionary entry as the canonical word.
    assert to_urdu("mujhay bohat khushi hai") == "مجھے بہت خوشی ہے"
    assert to_urdu("main ghar gaya") == "میں گھر گیا"


def test_to_urdu_keeps_punctuation():
    assert to_urdu("aaj subah barish ho rahi hai.") == "آج صبح بارش ہو رہی ہے."


def test_to_roman_dictionary_words():
    assert to_roman("مجھے کھانا چاہیے") == "mujhe khana chahiye"
    assert to_roman("سلام, کیا حال ہے؟") == "salam, kya haal hai؟"


def test_to_roman_keeps_urdu_punctuation():
    assert to_roman("آج صبح بارش ہو رہی ہے۔") == "aaj subah barish ho rahi hai۔"


def test_roundtrip_recovers_dictionary_words():
    result = roundtrip("mujhe khana chahiye, bohat bhook lagi hai")
    assert result["recovered"] == result["total"]
    assert result["rate"] == 1.0


def test_roundtrip_rate_is_honest_for_unknown_words():
    # A name is not in the vocabulary, so it does not survive the trip.
    result = roundtrip("mera naam awais hai")
    assert result["rate"] < 1.0
    assert result["recovered"] >= 3  # mera, naam and hai do survive


def test_transliterate_empty_text():
    assert to_urdu("") == ""
    assert to_roman("") == ""
