#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- variant C (aroma/topping: black garlic oil).

Writes one sentence (<=180 chars) to /output/entry.txt, then mirrors it to
entry.txt in the repo root inside try/except so a read-only repo never
crashes the run. Deterministic, no network, no secrets.
"""

import os

ENTRY = "A spoonful of black garlic oil swirled through the broth turns the noodles jet-black and glossy, and the steam smells of charred garlic and a ramen shop at midnight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
