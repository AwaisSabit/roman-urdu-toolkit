"""Performance check: time normalize + to_urdu on a 10,000-word text.

Run from the project root:
    PYTHONPATH=src .venv/bin/python scripts/performance.py

Writes the numbers to reports/performance.md.
"""

import os
import time

from romanurduforge.normalize import normalize
from romanurduforge.transliterate import to_roman, to_urdu

PARAGRAPH = (
    "mujhe khana chahiye, bohat bhook lagi hai. "
    "aaj subah barish ho rahi hai, main ghar ja raha hoon. "
    "salam, kya haal hai? mera dost acha hai, hum kal bazaar gaye. "
    "ye kitaab bohat achi hai, main ne school main parhi. "
    "tum kahan ja rahe ho? mujhe paani chahiye, bohat pyaas lagi hai. "
)


def make_text(target_words):
    words = PARAGRAPH.split()
    repeats = target_words // len(words) + 1
    text = " ".join(words * repeats)
    return " ".join(text.split()[:target_words])


def main():
    text = make_text(10_000)
    words = len(text.split())
    print(f"Text: {words} words, {len(text)} characters")
    print()

    start = time.perf_counter()
    normalized = normalize(text)
    elapsed = time.perf_counter() - start
    print(f"normalize : {elapsed:.3f} seconds")
    results = [("normalize", elapsed)]

    start = time.perf_counter()
    urdu = to_urdu(text)
    elapsed = time.perf_counter() - start
    print(f"to_urdu   : {elapsed:.3f} seconds")
    results.append(("to_urdu", elapsed))

    start = time.perf_counter()
    to_roman(urdu)
    elapsed = time.perf_counter() - start
    print(f"to_roman  : {elapsed:.3f} seconds")
    results.append(("to_roman", elapsed))

    start = time.perf_counter()
    normalize(text)
    to_urdu(text)
    elapsed = time.perf_counter() - start
    print(f"both      : {elapsed:.3f} seconds")
    print()
    print(f"Sample of the normalized text: {normalized[:120]}...")

    os.makedirs("reports", exist_ok=True)
    with open("reports/performance.md", "w", encoding="utf-8") as f:
        f.write("# RomanUrduForge performance\n\n")
        f.write(f"Measured by `scripts/performance.py` on a {words}-word "
                f"text ({len(text)} characters).\n\n")
        for name, seconds in results:
            f.write(f"- {name}: {seconds:.3f} seconds\n")
        f.write(f"- normalize + to_urdu together: "
                f"{results[0][1] + results[1][1]:.3f} seconds\n")
    print("Wrote reports/performance.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
