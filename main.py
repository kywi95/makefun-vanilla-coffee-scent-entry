"""Luxury Vanilla Coffee Room Scent Recipe — entry program.

Writes the short recipe (1-800 characters) to /output/entry.txt,
where the bounty gate reads it. /output is created if needed.

A simmer pot that smells like a hotel lobby with a bakery.
Gentle heat keeps the coffee round instead of bitter.
"""

import os

ENTRY = (
    "Velvet Lobby Simmer Pot (room scent only, never on skin). "
    "You need: 750 ml water, 30 g whole coffee beans, 1 split vanilla pod "
    "(or 5 ml vanilla extract), 2 cinnamon sticks, 3 g cocoa powder, "
    "1 strip of orange peel, and a pinch of salt. "
    "Method: add everything except the vanilla extract to a small pot, "
    "bring to the gentlest simmer (never a rolling boil), then keep on "
    "the lowest heat 45-60 minutes, topping up with hot water as needed. "
    "Stir in extract at the end if using it. "
    "Scent: warm roasted coffee first, then creamy vanilla and cocoa, "
    "with cinnamon spice and a bright orange lift. "
    "Safety: use only in a ventilated room, never leave unattended, "
    "keep away from children and pets, and discard after one day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
