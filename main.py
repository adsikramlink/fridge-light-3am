#!/usr/bin/env python3
"""The fridge light speaks at 3 a.m. — 160 characters or fewer."""

import os

ENTRY = (
    "That's your sister's last beef rendang you're 'just evening out' at "
    "3 a.m.; blame the cat at breakfast — I just lit the crime scene, "
    "you seasoned it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
