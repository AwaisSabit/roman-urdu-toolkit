# RomanUrduForge 1.0.0 — Release Notes

A pure Python toolkit for Roman Urdu text. Standard library only, no
dependencies.

## What is in this release

- **Core vocabulary**: 462 hand-written Roman Urdu words with Urdu script,
  English meanings and spelling variants; a variants map of 426 entries.
- **Normalizer and chat cleaner**: variant replacement, repeated-letter
  collapsing, chat abbreviation expansion (lol, btw, brb, thx and 30 more).
- **Language detector**: Roman Urdu, English or mixed, with confidence.
- **Tokenizer**: sentences and words, including Urdu script and the Urdu
  full stop.
- **Transliterators**: Roman to Urdu script and back, dictionary first
  with a rule-based character fallback; a round-trip check that reports
  how many words survive.
- **Spell corrector**: Levenshtein edit distance, top 3 suggestions,
  guarded so English words are never "corrected" into Roman Urdu words.
- **Phonetic key**: words that sound the same share a key
  ("phir" and "fir", "shukriya" and "sukriya").
- **Bilingual dictionary and translator**: English meanings for every
  word, and a word-by-word English gloss of a sentence.
- **Sentiment scorer**: lexicon-based (98 positive, 115 negative words)
  with negation handling.
- **Code-mixing score**: the fraction of English words, 0.0 to 1.0.
- **Stopwords, keywords and statistics**: about 90 stopwords, keyword
  extraction, and a one-dict stats helper.
- **Batch processor and CLI**: process text files line by line; ten
  subcommands (`normalize`, `transliterate`, `detect`, `correct`,
  `sentiment`, `translate`, `stats`, `phonetic`, `batch`, `demo`).
- **Examples**: three scripts showing real usage.

## Measured quality

- Language detection: 60/60 (100%) on the hand-labelled dev set — see the
  honest note in `reports/accuracy.md`, the number is optimistic.
- Transliteration: 147/147 words (100%) on vocabulary words.
- Round trip: 141/147 words recovered (95.9%).
- Sentiment: 39/40 (97.5%).
- Performance: 10,000 words in 0.023 s (normalize) and 0.016 s (to_urdu).
- Tests: 57 passing.

## Known limits

The transliteration fallback is approximate for unknown words and names;
the translation is a word-by-word gloss, not fluent English; the
sentiment scorer is a lexicon and cannot read context. All of this is
stated plainly in the README.
