"""One Word for the Boss: write the single entry word to /output/entry.txt."""
import os

WORD = "Bossnado"

# The gate: exactly one word, 1 to 30 characters, no spaces.
assert WORD and len(WORD) <= 30 and " " not in WORD and WORD == WORD.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(WORD)
print(WORD)
