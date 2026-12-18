"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan confession to /output/entry.txt.
Deterministic, standard library only, no network.
"""

LINE = (
    "I die at 11:47 every night on purpose: after six years of your "
    "brother's 2 a.m. ranked games, the movie ending is the only "
    "thing I can still take from this family."
)


import os


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
