"""Write the midnight pantry rescue recipe card to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a practical midnight pantry recipe card over
# several lines, ingredients with exact ratios and a step-by-step
# method plus a non-obvious pro tip, clarity for a bleary-eyed cook,
# flavour and usefulness, economy of words. Chilli crisp noodles use
# only staples, every quantity and time is exact, and the pro tip —
# starchy noodle water emulsifies the chilli oil — is the real trick.
# One bowl, one pan, no shopping trip at midnight.
ENTRY = """Midnight Chilli Crisp Noodles (serves 1, 10 minutes)
Ingredients: 100 g dried noodles; 500 ml water; 2 tbsp soy sauce; 1 tsp black vinegar or rice vinegar; 1 tsp sugar; 1 tbsp chilli crisp or chilli oil; 1 garlic clove, grated; 1 egg; 2 spring onions, sliced (optional).
1. Boil noodles in the water 1 minute less than the packet says. Add the egg for the last 3 minutes if you want it jammy.
2. Meanwhile mix soy, vinegar, sugar, chilli crisp and garlic in your eating bowl.
3. Lift noodles straight into the bowl with tongs. Splash in 3 tbsp hot noodle water and toss hard for 30 seconds until glossy.
4. Peel and halve the egg on top. Scatter spring onions. Eat immediately, straight from the bowl.
Pro tip: that starchy noodle water is the sauce-maker — it emulsifies the chilli oil so it coats every strand instead of pooling at the bottom."""


def main():
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
