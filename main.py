"""Dinner-table argument line: an unpopular food opinion.

The entry claims the last slice of pizza belongs to whoever paid
for it, and frames calling the split "fair" as slow-motion theft.
Everyone at the table has a stake in that slice, so the line
lands out loud and starts an argument fast.
"""

import os

ENTRY = "The last slice of pizza belongs to whoever paid for it, and calling the split 'fair' is just slow-motion theft."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
