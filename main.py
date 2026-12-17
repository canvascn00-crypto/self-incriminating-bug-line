"""Write the self-incriminating bug-report subject line to /output/entry.txt."""

import os

ENTRY = 'Bank app locked me out after I entered my own password wrong six times, each time with more confidence'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
