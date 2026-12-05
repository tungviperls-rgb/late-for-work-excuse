#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Prints the entry line to stdout and writes the exact same text to
``entry.txt`` in the output directory (``MAKEFUN_OUTPUT_DIR``, default
``/output``).

The excuse is a single line of spoken text: a real-person excuse for
being late to work with a surprising twist, steering clear of the usual
traffic / alarm clock / flat tyre material.
"""

import os

# The entry: one line, spoken as if arriving at the office door.
LINE = (
    "My cat walked across my laptop and resigned for me, "
    "so I spent the morning un-resigning."
)

MAX_LENGTH = 140


def main() -> None:
    # The entry must be exactly one line and fit the cap.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert len(LINE) <= MAX_LENGTH, (
        f"entry is {len(LINE)} characters, over the {MAX_LENGTH} cap"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
