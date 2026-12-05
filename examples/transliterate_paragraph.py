"""Transliterate a Roman Urdu paragraph to Urdu script and back.

Run from the project root:
    PYTHONPATH=src .venv/bin/python examples/transliterate_paragraph.py
"""

from romanurduforge import roundtrip, to_roman, to_urdu

PARAGRAPH = (
    "salam, kya haal hai? mera naam awais hai. "
    "aaj subah barish ho rahi hai, main ghar ja raha hoon. "
    "kal main ghar gaya aur acha khana khaya."
)

urdu = to_urdu(PARAGRAPH)
print("Roman Urdu:")
print(PARAGRAPH)
print()
print("Urdu script:")
print(urdu)
print()
print("Back to Roman:")
print(to_roman(urdu))
print()
result = roundtrip(PARAGRAPH)
print(f"Round trip: {result['recovered']}/{result['total']} words recovered "
      f"({result['rate'] * 100:.1f}%)")
