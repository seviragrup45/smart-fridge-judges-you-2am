"""What Your Smart Fridge Judges You For at 2 AM: one-line entry.

Chosen from 24 candidates against the judge brief (premise first,
punchline in the final word, relatable 2 AM specificity, originality).
Revision: the first draft ended on generic "the leftovers"; this version
names the exact shelf item, "the same pickles", so the slot-machine
punchline "reshuffle" lands on a concrete picture, and adds a gate
guard so nothing outside 1-180 characters can ever emit.
"""

import os

ENTRY = (
    "Fourth opening at 2:06 a.m. — I'm a fridge, not a slot machine; "
    "the same pickles don't reshuffle."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
