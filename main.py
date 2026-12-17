#!/usr/bin/env python3
"""1:8, 16 Hours, Never Squeeze — entry program. Writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "Stir 100g coarse coffee + 800g cold water (1:8) in jar; cover, steep 16h room-temp, filter twice, chill. Dilute 1:2 water/ice. Secret: don't squeeze grounds—that's the bitterness."
MAX_CHARS = 180

def main():
    assert ENTRY.strip() and len(ENTRY) <= MAX_CHARS
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}")

if __name__ == "__main__":
    main()
