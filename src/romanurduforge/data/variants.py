"""Spelling variants dictionary: variant spelling -> canonical spelling.

Built in two parts:
1. Every variant listed in the vocabulary entries (hand-written there).
2. EXTRA_VARIANTS below — extra messy spellings people actually type:
   doubled letters, h dropped or inserted, a/e/i swapped at word ends.

Safety rule, learned from the Rusent project: a variant is NEVER a word that
is itself a canonical Roman Urdu word or a common English word. So "he" is
not a variant of "hai", "or" is not a variant of "aur", and "so" is not a
variant of "sau" — the normalizer must never rewrite those.
"""

import re

from romanurduforge.data.vocabulary import VOCABULARY

_REPEAT_RE = re.compile(r"(.)\1{2,}")

EXTRA_VARIANTS = {
    # Doubled letters and stretched spellings
    "achaaa": "acha", "achaaaa": "acha", "achhha": "acha",
    "bohattt": "bohat", "bohott": "bohat", "bohottt": "bohat",
    "buhaat": "bohat", "bhtt": "bohat",
    "mujhee": "mujhe", "mujjhe": "mujhe",
    "meraa": "mera", "meraaa": "mera", "meriii": "meri",
    "tumhaaraa": "tumhara", "tumharii": "tumhari",
    "khushhh": "khush", "khushiii": "khushi", "khushii": "khushi",
    "theekkk": "theek", "theeek": "theek", "thheek": "theek",
    "jalddi": "jaldi", "jaldii": "jaldi", "jalldi": "jaldi",
    "khaanaa": "khana", "khaanaaa": "khana", "khanay": "khana",
    "jaanaa": "jana", "jaanaaa": "jana",
    "aanaa": "aana", "aannaa": "aana", "anaaa": "aana",
    "sunnaa": "sunna", "sunnna": "sunna", "sunoo": "sunna",
    "dekhnna": "dekhna", "dekhnaaa": "dekhna",
    "samajhh": "samajh", "samajhnaaa": "samajhna", "smajh": "samajh",
    "gharrr": "ghar", "ghaar": "ghar", "gharr": "ghar",
    "pyaarrr": "pyaar", "pyaaar": "pyaar", "pyarrr": "pyaar",
    "dosttt": "dost", "dostt": "dost", "doost": "dost",
    "yaarrr": "yaar", "yaaar": "yaar", "yaarr": "yaar",
    "shukriyaaa": "shukriya", "shukriyaaaa": "shukriya", "shukryaaa": "shukriya",
    # h dropped or inserted
    "mujay": "mujhe", "mujey": "mujhe", "mujh": "mujhe",
    "tumara": "tumhara", "tumari": "tumhari", "tumare": "tumhare",
    "hamaray": "hamare",
    "kaha": "kahan", "kahaaan": "kahan",
    "chaye": "chahiye", "chay": "chahiye", "chahiay": "chahiye",
    "nah": "nahi", "nahe": "nahi", "nahii": "nahi", "nhi": "nahi",
    "hain": "hain", "hen": "hain", "han": "hain",
    "raa": "raha",
    "tek": "theek",
    "boht": "bohat", "bht": "bohat", "bhot": "bohat",
    "ziyada": "zyada", "ziada": "zyada", "zyadaa": "zyada",
    "khas": "khaas",
    "sham": "shaam",
    "subha": "subah", "suba": "subah", "subh": "subah",
    # a / e / i swaps at word ends
    "achee": "achi", "achay": "ache", "achaa": "acha",
    "buray": "bura", "burii": "buri", "bure": "bura",
    "baray": "bara", "barii": "bari", "bare": "bara",
    "chotay": "chota", "chotii": "choti", "chote": "chota",
    "nayay": "naya", "nayii": "nayi", "naye": "naya",
    "puranay": "purana", "puranii": "purani", "purane": "purana",
    "kitnay": "kitne", "kitnii": "kitne", "kitnaa": "kitna",
    "kesay": "kaise", "kesy": "kaise", "kaisy": "kaise",
    "tumhain": "tum", "tumhen": "tum", "tumen": "tum",
    "humain": "hum", "humen": "hum", "hamein": "hum",
    "meray": "mere",
    "apkaa": "aapka", "aapki": "aapka", "apka": "aapka",
    "sabsee": "sabse", "sabsay": "sabse",
    "kuchh": "kuch", "kuchhh": "kuch",
    "koii": "koi", "koiii": "koi",
    # Common typos and chat spellings
    "accha": "acha", "achhaa": "acha",
    "bohot": "bohat", "bohut": "bohat", "bahut": "bohat",
    "mujhay": "mujhe", "mujhy": "mujhe",
    "krna": "karna", "krta": "karta", "krti": "karti",
    "jldi": "jaldi", "jldii": "jaldi",
    "thk": "theek", "thkk": "theek",
    "kia": "kya", "kyaa": "kya",
    "kyu": "kyun",
    "orr": "aur",
}


def _build_variants():
    """Invert the vocabulary variant lists, then layer the extras on top.

    A variant that is itself a canonical vocabulary word is skipped, so a
    real word is never rewritten into a different word. For every variant
    with a stretched letter run, its collapsed form (at most two of the
    same letter) is mapped too, so "bohatttt" and "bohattt" both reach
    "bohat" no matter how many times the letter was typed.
    """
    mapping = {}
    for canonical, (_urdu, _english, variants) in VOCABULARY.items():
        for variant in variants:
            if variant != canonical and variant not in VOCABULARY:
                mapping[variant] = canonical
    for variant, canonical in EXTRA_VARIANTS.items():
        if variant not in VOCABULARY:
            mapping.setdefault(variant, canonical)
    for variant, canonical in list(mapping.items()):
        collapsed = _REPEAT_RE.sub(r"\1\1", variant)
        if collapsed != variant and collapsed not in VOCABULARY:
            mapping.setdefault(collapsed, canonical)
    return mapping


VARIANTS = _build_variants()
