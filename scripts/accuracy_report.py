"""Accuracy report for RomanUrduForge.

Measures four real numbers on hand-labelled sets and writes them to
reports/accuracy.md. Nothing here is polished — the script prints the
numbers it actually measured.

    PYTHONPATH=src .venv/bin/python scripts/accuracy_report.py

Sets:
- Language detection: 60 sentences (20 Roman Urdu, 20 English, 20 mixed).
- Transliteration: 30 Roman Urdu sentences with hand-written expected
  Urdu script, scored word by word.
- Round trip: the same 30 sentences, Roman -> Urdu -> Roman.
- Sentiment: 40 hand-labelled sentences (15 positive, 15 negative,
  10 neutral).
"""

import re

from romanurduforge.detect import detect
from romanurduforge.sentiment import sentiment
from romanurduforge.transliterate import roundtrip, to_urdu

# ---------------------------------------------------------------- detection

DETECTION_SET = [
    # Roman Urdu (20)
    ("mujhe khana chahiye, bohat bhook lagi hai", "roman_urdu"),
    ("salam, kya haal hai?", "roman_urdu"),
    ("aaj subah barish ho rahi hai", "roman_urdu"),
    ("kal main ghar gaya aur acha khana khaya", "roman_urdu"),
    ("tum kahan ja rahe ho?", "roman_urdu"),
    ("mera dost acha hai", "roman_urdu"),
    ("mujhe bohat bhook lagi hai", "roman_urdu"),
    ("aap kaise hain?", "roman_urdu"),
    ("ye kitaab bohat achi hai", "roman_urdu"),
    ("main school ja raha hoon", "roman_urdu"),
    ("ammi ne khana banaya", "roman_urdu"),
    ("bachay school ja rahe hain", "roman_urdu"),
    ("aaj shaam hum bazaar gaye", "roman_urdu"),
    ("mujhe paani chahiye", "roman_urdu"),
    ("tumhara bhai kahan hai?", "roman_urdu"),
    ("ye ghar bohat bara hai", "roman_urdu"),
    ("hum sab dost hain", "roman_urdu"),
    ("kya tum ne khana khaya?", "roman_urdu"),
    ("aaj raat chaand bohat sundar hai", "roman_urdu"),
    ("mujhe neend aa rahi hai", "roman_urdu"),
    # English (20)
    ("The book is on the table and it is very good", "english"),
    ("I am going to school tomorrow morning", "english"),
    ("Please help me with this question", "english"),
    ("The weather is very nice today", "english"),
    ("She is reading a book in the library", "english"),
    ("We went to the market yesterday", "english"),
    ("This is a very difficult problem", "english"),
    ("He works in an office in Lahore", "english"),
    ("The children are playing in the garden", "english"),
    ("I really like this song", "english"),
    ("What time is the meeting tomorrow?", "english"),
    ("The food was delicious and fresh", "english"),
    ("My teacher is very kind and helpful", "english"),
    ("They are watching a film tonight", "english"),
    ("The train arrived late this morning", "english"),
    ("Can you please open the window?", "english"),
    ("This house is very big and beautiful", "english"),
    ("I have three brothers and one sister", "english"),
    ("The exam was easy and short", "english"),
    ("We need more time to finish the work", "english"),
    # Mixed (20)
    ("mujhe ye book chahiye, it is very good", "mixed"),
    ("kal main school ja raha hoon, I have an exam", "mixed"),
    ("ye khana is very tasty, mujhe bohat pasand aaya", "mixed"),
    ("aaj weather bohat acha hai, perfect for cricket", "mixed"),
    ("mujhe apna homework complete karna hai tonight", "mixed"),
    ("ye mobile is very expensive, main nahi le sakta", "mixed"),
    ("please mujhe paani do, I am very thirsty", "mixed"),
    ("kal hum shopping karne gaye, it was so much fun", "mixed"),
    ("mera friend bohat acha hai, he always helps me", "mixed"),
    ("ye question is very difficult, mujhe samajh nahi aa raha", "mixed"),
    ("aaj office main bohat kaam hai, I am so tired", "mixed"),
    ("tum ne mera message parha? please reply karo", "mixed"),
    ("ye film is amazing, mujhe bohat pasand aayi", "mixed"),
    ("main kal se gym join kar raha hoon, wish me luck", "mixed"),
    ("mujhe ye dress bohat pasand hai, it is so beautiful", "mixed"),
    ("aaj raat party hai, are you coming?", "mixed"),
    ("ye laptop is very fast, main ne kal khareeda", "mixed"),
    ("mujhe english seekhni hai, it is very important", "mixed"),
    ("tumhara phone is ringing, jaldi uthao", "mixed"),
    ("aaj match bohat exciting tha, we won by ten runs", "mixed"),
]

# ---------------------------------------------------------- transliteration

TRANSLITERATION_SET = [
    ("mujhe khana chahiye", "مجھے کھانا چاہیے"),
    ("salam, kya haal hai?", "سلام, کیا حال ہے?"),
    ("aaj subah barish ho rahi hai", "آج صبح بارش ہو رہی ہے"),
    ("kal main ghar gaya aur acha khana khaya", "کل میں گھر گیا اور اچھا کھانا کھایا"),
    ("tum kahan ja rahe ho?", "تم کہاں جا رہے ہو?"),
    ("mera dost acha hai", "میرا دوست اچھا ہے"),
    ("mujhe bohat bhook lagi hai", "مجھے بہت بھوک لگی ہے"),
    ("aap kaise hain?", "آپ کیسے ہیں?"),
    ("ye kitaab bohat achi hai", "یہ کتاب بہت اچھی ہے"),
    ("main school ja raha hoon", "میں اسکول جا رہا ہوں"),
    ("ammi ne khana banaya", "امی نے کھانا بنایا"),
    ("bachay school ja rahe hain", "بچے اسکول جا رہے ہیں"),
    ("aaj shaam hum bazaar gaye", "آج شام ہم بازار گئے"),
    ("mujhe paani chahiye", "مجھے پانی چاہیے"),
    ("tumhara bhai kahan hai?", "تمہارا بھائی کہاں ہے?"),
    ("ye ghar bohat bara hai", "یہ گھر بہت بڑا ہے"),
    ("main kal ghar ja raha hoon", "میں کل گھر جا رہا ہوں"),
    ("us ne mujhe kitaab di", "اس نے مجھے کتاب دی"),
    ("hum sab dost hain", "ہم سب دوست ہیں"),
    ("kya tum ne khana khaya?", "کیا تم نے کھانا کھایا?"),
    ("aaj raat chaand bohat sundar hai", "آج رات چاند بہت سندر ہے"),
    ("mujhe neend aa rahi hai", "مجھے نیند آ رہی ہے"),
    ("ye kaam mushkil hai, lekin main kar raha hoon", "یہ کام مشکل ہے, لیکن میں کر رہا ہوں"),
    ("bhai, mujhe madad chahiye", "بھائی, مجھے مدد چاہیے"),
    ("aaj jumma hai", "آج جمعہ ہے"),
    ("mera beta school jata hai", "میرا بیٹا اسکول جاتا ہے"),
    ("ye phool bohat khoobsurat hai", "یہ پھول بہت خوبصورت ہے"),
    ("mujhe aaj bohat khushi hai", "مجھے آج بہت خوشی ہے"),
    ("tum jaldi aao, der ho rahi hai", "تم جلدی آؤ, دیر ہو رہی ہے"),
    ("kya ye sach hai?", "کیا یہ سچ ہے?"),
]

# ---------------------------------------------------------------- sentiment

SENTIMENT_SET = [
    # Positive (15)
    ("mujhe ye khana bohat acha laga, shukriya dost", "positive"),
    ("aaj bohat khushi hai, sab theek hai", "positive"),
    ("ye jagah bohat khoobsurat hai, mujhe pasand aayi", "positive"),
    ("zabardast! khana, mahaul aur log sab kuch acha tha", "positive"),
    ("mujhe ye dost bohat pasand hai, wo bohat acha hai", "positive"),
    ("aaj ka din bohat acha tha, khushi hi khushi", "positive"),
    ("ye kitaab bohat achi hai, main ne bohat kuch seekha", "positive"),
    ("shukriya, tumhari madad se kaam ho gaya", "positive"),
    ("mujhe ye geet bohat pasand hai, bohat khoobsurat hai", "positive"),
    ("aaj barish aur chai, bohat maza aaya", "positive"),
    ("ye school bohat acha hai, ustad bohat ache hain", "positive"),
    ("mujhe apni kamyaabi par bohat khushi hai", "positive"),
    ("aaj hum ne match jeeta, bohat khushi hai", "positive"),
    ("ye tohfa bohat acha hai, shukriya ammi", "positive"),
    ("sukoon aur aman, aaj ka din bohat acha tha", "positive"),
    # Negative (15)
    ("ye bohat bura hai, mujhe gussa aa raha hai", "negative"),
    ("mujhe dukh hai, mera dost chala gaya", "negative"),
    ("ye khana nahi acha hai", "negative"),
    ("aaj bohat mushkil din tha, sab kuch kharab ho gaya", "negative"),
    ("mujhe dard ho raha hai, main beemar hoon", "negative"),
    ("ye kaam bohat mushkil hai, mujhe samajh nahi aa raha", "negative"),
    ("paise zaya ho gaye, kabhi dobara nahi aaunga", "negative"),
    ("mujhe bohat gussa hai, ye ghalat hai", "negative"),
    ("aaj barish main bheeg gaya, bohat takleef hai", "negative"),
    ("ye film bohat buri thi, waqt zaya ho gaya", "negative"),
    ("mujhe neend nahi aa rahi, bohat pareshani hai", "negative"),
    ("mera mobile kho gaya, bohat dukh hai", "negative"),
    ("ye dukaan wala dhoka deta hai, kabhi mat jana", "negative"),
    ("aaj imtihan bohat mushkil tha, main haar gaya", "negative"),
    ("ghar main koi nahi hai, bohat tanhai hai", "negative"),
    # Neutral (10)
    ("aaj barish ho rahi hai, main ghar ja raha hoon", "neutral"),
    ("kal main school gaya aur ghar aaya", "neutral"),
    ("ye kitaab mere table par hai", "neutral"),
    ("mujhe paani chahiye", "neutral"),
    ("aaj jumma hai", "neutral"),
    ("mera beta school jata hai", "neutral"),
    ("tum kahan ja rahe ho?", "neutral"),
    ("aaj subah main ne chai pee", "neutral"),
    ("ye ghar bohat bara hai", "neutral"),
    ("kal hum bazaar gaye", "neutral"),
]


def _words(text):
    return [w for w in re.split(r"\s+", text.strip()) if w]


def main():
    lines = []
    lines.append("# RomanUrduForge accuracy report")
    lines.append("")
    lines.append("Measured by `scripts/accuracy_report.py` on hand-labelled "
                 "sets. These are the real numbers, not polished ones.")
    lines.append("")
    lines.append("Honest note: the detection marker lists were tuned against "
                 "this same set while the detector was being built, so the "
                 "detection number is optimistic — on unseen chat text it "
                 "will be lower. The transliteration set only uses words "
                 "from the vocabulary, so it measures the dictionary path, "
                 "not unknown words.")
    lines.append("")

    # Detection
    correct = 0
    per_label = {}
    for text, expected in DETECTION_SET:
        got = detect(text)["label"]
        if got == expected:
            correct += 1
        per_label.setdefault(expected, [0, 0])
        per_label[expected][1] += 1
        if got == expected:
            per_label[expected][0] += 1
    accuracy = correct / len(DETECTION_SET)
    lines.append(f"## Language detection: {correct}/{len(DETECTION_SET)} "
                 f"({accuracy * 100:.1f}%)")
    for label, (good, total) in per_label.items():
        lines.append(f"- {label}: {good}/{total} ({good / total * 100:.1f}%)")
    lines.append("")

    # Transliteration
    total_words = 0
    right_words = 0
    for roman, expected_urdu in TRANSLITERATION_SET:
        got = to_urdu(roman)
        expected = _words(expected_urdu)
        actual = _words(got)
        for a, b in zip(actual, expected):
            total_words += 1
            if a == b:
                right_words += 1
    word_accuracy = right_words / total_words if total_words else 0.0
    lines.append(f"## Transliteration (Roman -> Urdu): "
                 f"{right_words}/{total_words} words "
                 f"({word_accuracy * 100:.1f}%)")
    lines.append(f"Measured on {len(TRANSLITERATION_SET)} sentences.")
    lines.append("")

    # Round trip
    recovered = 0
    total = 0
    for roman, _expected in TRANSLITERATION_SET:
        result = roundtrip(roman)
        recovered += result["recovered"]
        total += result["total"]
    rt_rate = recovered / total if total else 0.0
    lines.append(f"## Round trip (Roman -> Urdu -> Roman): "
                 f"{recovered}/{total} words recovered "
                 f"({rt_rate * 100:.1f}%)")
    lines.append("")

    # Sentiment
    correct = 0
    per_label = {}
    for text, expected in SENTIMENT_SET:
        got = sentiment(text)["label"]
        if got == expected:
            correct += 1
        per_label.setdefault(expected, [0, 0])
        per_label[expected][1] += 1
        if got == expected:
            per_label[expected][0] += 1
    accuracy = correct / len(SENTIMENT_SET)
    lines.append(f"## Sentiment: {correct}/{len(SENTIMENT_SET)} "
                 f"({accuracy * 100:.1f}%)")
    for label, (good, total) in per_label.items():
        lines.append(f"- {label}: {good}/{total} ({good / total * 100:.1f}%)")
    lines.append("")

    report = "\n".join(lines)
    print(report)
    import os
    os.makedirs("reports", exist_ok=True)
    with open("reports/accuracy.md", "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print("Wrote reports/accuracy.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
