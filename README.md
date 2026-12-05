# RomanUrduForge — Roman Urdu Toolkit

A pure Python library for Roman Urdu text — the way Pakistanis actually
type Urdu in Latin letters. Normalize messy chat spellings, transliterate
between Roman Urdu and Urdu script, correct spelling, translate word by
word, score sentiment, and measure how much English is mixed in.

**No dependencies.** Just the standard library, so anyone can `pip install`
it anywhere. Python 3.10 or newer.

Built as part of a 30-day portfolio challenge, Nov–Dec 2026.

## Install

```bash
pip install romanurduforge
```

Or from source:

```bash
git clone https://github.com/AwaisSabit/roman-urdu-toolkit
cd roman-urdu-toolkit
pip install -e .
```

## Quick start

```python
from romanurduforge import normalize, to_urdu, detect, sentiment, translate

normalize("mujhay bohattt khushii hai")
# 'mujhe bohat khushi hai'

to_urdu("mujhe khana chahiye, bohat bhook lagi hai")
# 'مجھے کھانا چاہیے, بہت بھوک لگی ہے'

detect("mujhe ye book chahiye, it is very good")
# {'label': 'mixed', 'confidence': 0.71, 'roman_markers': 2, 'english_markers': 5}

sentiment("ye khana bohat acha hai, shukriya dost")
# {'label': 'positive', 'score': 1.0, 'positive': 3, 'negative': 0}

translate("mujhe khana chahiye")
# {'gloss': 'me to eat need', 'unknown': []}
```

## What it does

| Function | What it does |
|---|---|
| `normalize(text)` | Replaces spelling variants with their canonical form, lowercases, collapses repeated letters. |
| `clean_chat(text)` | Expands chat abbreviations (lol, btw, brb), collapses repeats and extra punctuation. |
| `detect(text)` | Returns `roman_urdu`, `english` or `mixed`, with a confidence. |
| `tokenize(text)` / `tokenize_words(text)` | Splits text into sentences and words, including Urdu script. |
| `to_urdu(text)` | Roman Urdu to Urdu script (dictionary first, character rules as fallback). |
| `to_roman(text)` | Urdu script back to Roman Urdu. |
| `roundtrip(text)` | Roman → Urdu → Roman, reporting how many words survive. |
| `correct(word)` | Edit-distance spelling suggestions (top 3, distance 1–2). |
| `correct_text(text)` | Corrects each word in a sentence. |
| `phonetic(word)` / `sounds_like(a, b)` | Sound keys, so "phir" and "fir" match. |
| `translate_word(word)` / `translate(text)` | English meanings and a word-by-word gloss. |
| `sentiment(text)` | Lexicon-based positive / negative / neutral with a score. |
| `code_mixing(text)` | Fraction of English words, 0.0 (pure Roman Urdu) to 1.0 (pure English). |
| `remove_stopwords(text)` | Removes about 90 common Roman Urdu stopwords. |
| `keywords(text, n=5)` | The most frequent meaningful words with counts. |
| `stats(text)` | Word/sentence counts, average word length, language ratios, code mixing. |
| `process_file(in, op, out)` | Batch-process a text file line by line. |

## The vocabulary

The heart of the library is a hand-written vocabulary of **462 common
Roman Urdu words**, each with its Urdu script, its English meaning, and its
common spelling variants — plus a variants map of **426 entries** (doubled
letters, dropped h, a/e/i swaps). All data is plain Python text files that
ship with the library.

## Command line

```bash
romanurduforge normalize "mujhay bohattt khushii hai"
# mujhe bohat khushi hai

romanurduforge transliterate --to urdu "mujhe khana chahiye"
# مجھے کھانا چاہیے

romanurduforge transliterate --to roman "مجھے کھانا چاہیے"
# mujhe khana chahiye

romanurduforge detect "mujhe ye book chahiye, it is very good"
# mixed (confidence 0.71, roman markers 2, english markers 5)

romanurduforge correct mujhee
# mujhe (distance 1)

romanurduforge sentiment "ye khana bohat acha hai"
# positive (score 1.0, positive 2, negative 0)

romanurduforge translate "mujhe khana chahiye"
# me to eat need

romanurduforge stats "mujhe khana chahiye, bohat bhook lagi hai"
# words: 7, sentences: 1, average_word_length: 4.86, ...

romanurduforge phonetic phir fir
# phir: fr, fir: fr, Sounds alike!

romanurduforge batch input.txt output.txt --operation normalize
# Processed 3 lines with 'normalize' -> output.txt

romanurduforge demo
# A worked example through every feature
```

Run `romanurduforge --help` or `romanurduforge <command> --help` for details.

## Accuracy (real numbers)

Measured by `scripts/accuracy_report.py` on hand-labelled sets — see
`reports/accuracy.md` for the full report.

- **Language detection: 60/60 (100%)** — 20 Roman Urdu, 20 English, 20 mixed.
  Honest note: the marker lists were tuned against this same set while the
  detector was being built, so the number is optimistic. On unseen chat
  text it will be lower.
- **Transliteration (Roman → Urdu): 147/147 words (100%)** — on 30
  sentences built from vocabulary words. This measures the dictionary
  path; unknown words use the approximate character fallback.
- **Round trip (Roman → Urdu → Roman): 141/147 words (95.9%)** — the
  words lost are mostly names and words with more than one valid spelling.
- **Sentiment: 39/40 (97.5%)** — the one miss is a sentence where a
  positive word ("dost") and a negative word ("dukh") cancel each other
  out; a lexicon cannot tell that "my friend left" is sad.

## Performance

Measured by `scripts/performance.py` on a 10,000-word text
(53,269 characters): `normalize` 0.023 seconds, `to_urdu` 0.016 seconds,
`to_roman` 0.011 seconds. See `reports/performance.md`.

## Honest limitations

- **The transliteration fallback is approximate.** Words in the vocabulary
  are exact; unknown words are built letter by letter, and Roman Urdu
  spelling does not mark short vowels, so "lagi" and "bana" cannot both
  be got right by rules alone. Names (like "awais") are approximate too.
- **The translation is a word-by-word gloss, not fluent translation.**
  "mujhe khana chahiye" becomes "me to eat need" — it tells you what
  each word means, it does not read like English.
- **The sentiment scorer is a lexicon, not a model.** It counts positive
  and negative words and flips on "nahi". It cannot understand sarcasm,
  context, or a sentence where positive and negative words cancel out.
- **The detector uses marker words.** Short texts with no marker words
  fall back to English with zero confidence, and words spelled the same
  in both languages ("is", "the") cannot be told apart by markers alone.
- **The spell corrector only suggests close matches** (distance 1 or 2,
  same first letter). It deliberately never "corrects" English words:
  "he" stays "he" and "they" stays "they". This exact bug existed in the
  Rusent project, where "he" became "hai" — it is guarded by tests here.
- **The vocabulary is everyday language.** It covers greetings, family,
  food, time, feelings and common verbs; it does not cover technical
  terms, slang that changes every year, or Pakistani names and cities.

## Examples

The `examples/` folder has three short scripts showing real usage:

- `clean_chat_log.py` — clean a messy chat log
- `transliterate_paragraph.py` — transliterate a paragraph and back
- `analyse_reviews.py` — score the sentiment of Roman Urdu reviews

Run one from the project root, for example:

```bash
PYTHONPATH=src python examples/analyse_reviews.py
```

## Tests

```bash
python -m pytest -q
# 57 passed
```

## Version 1.0.0

See `RELEASE_NOTES.md` for what is in this release.
