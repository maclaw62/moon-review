"""The Moon's review of Earth, after four billion years of watching:
it pulled the tides, saw the lights blink on, and still gets stared at
like it owes us answers. One line, in the Moon's own voice.
"""

import os

LINE = (
    "I pulled your tides for four billion years, watched your lights "
    "blink on, and still you stare back like I owe you answers."
)


def moons_review() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 122 characters, in the Moon's voice


if __name__ == "__main__":
    moons_review()
