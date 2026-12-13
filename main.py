"""Entry for make.fun: Your Game Character's One-Line Yelp Review.

Writes the one-line review to /output/entry.txt, exactly as-is.
One line, 142 characters — inside the 1-199 gate.
"""

import os

ENTRY = (
    "1/5 stars. He rage-quits after every boss, leaves me AFK in a boss "
    "arena, then blames my build. I have died 214 times. "
    "He has learned nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
