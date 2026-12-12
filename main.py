"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to /output/entry.txt,
in the wallet's own voice, naming what emptied it.
"""

import os

ENTRY = (
    "Rent didn't kill me. 'One drink' at 6 p.m. did: $118, "
    "his coworkers' taxi, Big Spender on karaoke. "
    "Today I'm $4.12 and confidence isn't legal tender."
)


def main() -> None:
    # Gate: UTF-8 text, 1..200 characters, one line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
