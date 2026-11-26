"""Rejected Olympic Sports entry.

Writes one funny single-line sport the Olympics turned down.
Deterministic: no randomness, no network, no clock.
"""

import os


LINE = (
    "Synchronised Sighing: pairs sigh in perfect unison; "
    "the judges deduct points if either athlete looks "
    "even slightly hopeful."
)


def main():
    # Gate: exactly one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip(), "entry line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
