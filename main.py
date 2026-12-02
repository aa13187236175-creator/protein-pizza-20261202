#!/usr/bin/env python3
"""Write one short pitch for the 1 kg high-protein pizza to /output/entry.txt.

Entry for make.fun's "Pitch the 1 kg High-Protein Pizza" bounty: what
goes in it, how a whole kilo of pizza still lands a high protein
count, and why it is worth baking — a pitch that should make the
reader want to bake it tonight.
"""

import os

LINE = ("This 1 kg pizza eats like a cheat meal and lifts like a gym "
        "session. The base is 400 g Greek yogurt and 300 g self-raising "
        "flour, rolled thin and baked at 220 C for 12 minutes; on top go "
        "150 g chicken breast, 100 g low-fat mozzarella, 50 g turkey "
        "pepperoni and a spoonful of tomato sauce, with oregano and "
        "chilli flakes. The whole kilo carries about 130 g of protein, "
        "roughly 30 g a slice, because the crust itself is protein, not "
        "just the toppings. It is cheap, fast, and feeds four hungry "
        "people or one very committed lifter, and it proves a pizza can "
        "be the meal prep. Bake it tonight.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
