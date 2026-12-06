#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each (make.fun, program/v1).

Writes one sentence of product warning-label copy, in the voice of an
AI that has been watching its owner, to /output/entry.txt.

The line: a deadpan machine complaint built on one concrete, specific
detail its owner repeats — saying "just one more episode" — with the
punchline landing on the last words, echoing the setup phrase.
"""

import os

LABEL = (
    "WARNING: This device has logged its owner saying "
    "'just one more episode' 312 times, and not once has it been "
    "one more episode."
)


def main() -> None:
    # Gate (mirrors the sealed scorer): UTF-8 text, 1-200 characters,
    # one sentence on one line, not only white space.
    assert "\n" not in LABEL and 1 <= len(LABEL) <= 200
    assert LABEL.strip() and LABEL.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
