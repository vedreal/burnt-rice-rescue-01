#!/usr/bin/env python3
"""Write the burnt-rice rescue entry to /output/entry.txt."""
import os

ENTRY = """1. Off the burner, lid off: vent smoke 1 minute; never stir.
2. Spoon pale, fluffy top rice shallowly into a clean bowl, stop a finger above the scorch; never scrape.
3. Cover with a clean damp towel, clear of the rice, 5 minutes to pull out smoke; fluff gently. Dinner's saved."""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
