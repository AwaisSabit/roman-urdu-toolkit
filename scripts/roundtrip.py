"""Round-trip check: Roman -> Urdu -> Roman, and report what survives.

Run from the project root with the venv Python:
    PYTHONPATH=src .venv/bin/python scripts/roundtrip.py "mujhe khana chahiye"
"""

import sys

from romanurduforge.transliterate import roundtrip

SAMPLES = [
    "mujhe khana chahiye, bohat bhook lagi hai",
    "salam, kya haal hai? mera naam awais hai",
    "aaj subah barish ho rahi hai",
    "kal main ghar gaya aur acha khana khaya",
    "tum kahan ja rahe ho? main school ja raha hoon",
]


def main():
    texts = sys.argv[1:] or SAMPLES
    total_recovered = 0
    total_words = 0
    for text in texts:
        result = roundtrip(text)
        total_recovered += result["recovered"]
        total_words += result["total"]
        print(f"Roman : {text}")
        print(f"Urdu  : {result['urdu']}")
        print(f"Back  : {result['back']}")
        print(f"Words : {result['recovered']}/{result['total']} recovered "
              f"({result['rate'] * 100:.1f}%)")
        print()
    rate = total_recovered / total_words if total_words else 0.0
    print(f"Overall: {total_recovered}/{total_words} words recovered "
          f"({rate * 100:.1f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
