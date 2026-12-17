#!/usr/bin/env python3
"""1:8, 16 Hours, Never Squeeze.

Writes the cold-brew concentrate recipe (the judged entry text) to
$OUTPUT_PATH, defaulting to /output/entry.txt. The recipe is a fixed
string, so every run produces byte-identical output.
"""

import os
from pathlib import Path

# 100g coffee to 800g water is the 1:8 concentrate ratio; the 1:2
# dilution at serving time lands the cup near 1:16 overall.
RECIPE = (
    "Stir 100g coarse coffee + 800g cold water (1:8) in jar; cover, "
    "steep 16h room-temp, filter twice, chill. Dilute 1:2 water/ice. "
    "Secret: don't squeeze grounds—that's the bitterness."
)
MAX_CHARS = 180

# Every part the brief demands, checked before anything is written:
# exact grams, both ratios, grind cue, jar, steep time, double filter,
# chilling, and the anti-bitterness secret.
REQUIRED = ("100g", "800g", "1:8", "coarse", "jar", "16h",
            "filter twice", "chill", "1:2", "squeeze")


def main() -> None:
    assert RECIPE.strip(), "recipe must not be empty"
    assert len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} chars, cap is {MAX_CHARS}"
    missing = [part for part in REQUIRED if part not in RECIPE]
    assert not missing, f"recipe is missing required parts: {missing}"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()
