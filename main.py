"""One Pan, One Perfect Omelette.

Writes the complete omelette recipe to /output/entry.txt
(or to a path given as the first argument, for local testing).
Python 3.13 standard library only; no network access.
"""

import os
import sys

ENTRY = """THE PERFECT OMELETTE

You need: 3 large eggs, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, a pinch of salt, a pinch of pepper, 1 tsp cold water.

1. Whisk the eggs, salt, pepper and water for 20 seconds until no white streaks remain -- this keeps it fluffy.
2. Melt the butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming, not brown.
3. Pour in the eggs. Stir gently for 20 seconds, then stop and let the bottom set for 30 seconds.
4. While the top is still wet, scatter the cheese and chives on one half, fold over, slide onto a warm plate, rest 30 seconds and serve.

Variations: (1) Kimchi & cheddar -- fold in 2 tbsp chopped kimchi with the cheese. (2) Smoky Spanish -- add 2 tbsp diced chorizo and a pinch of smoked paprika.

Tips: (1) Stop while the centre is soft, glossy and pale gold; the pan's leftover heat finishes it. (2) Medium heat only -- high heat makes rubber. (3) Warm the plate first, or it cools and toughens in seconds.
"""


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
