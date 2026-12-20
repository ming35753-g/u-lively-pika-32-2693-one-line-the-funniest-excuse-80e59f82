"""One Line: The Funniest Excuse for Calling in Sick.

Writes the single-line excuse to /output/entry.txt, as the
competition harness expects. The line is kept under the
160-character gate limit and contains no newline of its own.
"""

import os

# The entry: a concrete absurd detail (something coughed back)
# escalated deadpan into a workplace rule (no plus-one).
EXCUSE = (
    "Can't come in today: I coughed up something that coughed back, "
    "and HR said I'm not allowed a plus-one."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
