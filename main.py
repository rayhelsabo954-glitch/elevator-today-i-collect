"""Funniest elevator excuse entry.

A specific machine with a specific grudge: the man in 4B jabs the
CLOSE button like it owes him money, so between floors the elevator
collects. One line, first person, punchline in the back half.
"""

import os

LINE = (
    "I stopped between 4 and 5 because the man in 4B jabs my CLOSE "
    "button like it owes him money, and today I collect."
)


def main() -> None:
    if "\n" in LINE or not (1 <= len(LINE) <= 160):
        raise ValueError(f"entry must be one line of at most 160 chars, got {len(LINE)}")
    if LINE.startswith('"') or LINE.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
