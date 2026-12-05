"""Clean a messy chat log with RomanUrduForge.

Run from the project root:
    PYTHONPATH=src .venv/bin/python examples/clean_chat_log.py
"""

from romanurduforge import clean_chat, normalize

CHAT_LOG = [
    "omg mujhay bohattt khushii hai lol!!!",
    "brb, thx btw kal miltay hain",
    "soooo achhaaa khana tha yaar!!!!",
    "idk yaar, mujhay nahi pata, tbh",
    "acha theek hai, main aa raha hoon, omw",
]

for line in CHAT_LOG:
    print(f"Before: {line}")
    print(f"After : {clean_chat(line)}")
    print()

# normalize() alone, without abbreviation expansion:
print("normalize only:", normalize("mujhay bohattt khushii hai"))
