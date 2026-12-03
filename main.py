#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt."""

import os

ENTRY = "I read all three paragraphs, drafted a beautiful reply in my head, then my thumb \u2014 a coward with one job \u2014 hit send on k."

def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
