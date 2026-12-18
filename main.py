"""Worst advice, courtroom mechanism.

Counting wedding toast guards its round.
This names victim and setting: the advice
that sounds kind everywhere else, given by
a lawyer minutes before testimony.
"""

import os

TEXT = "'Just be yourself,' said my lawyer, right before I testified."


def main() -> None:
    """Emit the gated line."""
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
