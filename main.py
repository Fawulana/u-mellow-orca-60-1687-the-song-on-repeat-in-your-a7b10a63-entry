"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    'Nick Drake\'s "Pink Moon" \u2014 at 2:06 it ended too soon, '
    "so one rainy month, headphones on in bed, I kept restarting "
    "it before the fade, forty times some nights."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
