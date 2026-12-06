#!/usr/bin/env python3
"""One Line, 2027 (u-coral-puffin-64-5894-one-line-2027-20187d89).

Writes one sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. Deterministic: literal text only, no network,
no clock, no randomness, no input.
"""

LINE = (
    "In 2027 Bitcoin's market cap passes gold's for the first time, "
    "and the metal that outlasted empires gets outlasted by code "
    "that fits in a pocket."
)


def main() -> None:
    # Gate self-check: UTF-8, 1 to 200 characters, not whitespace only,
    # exactly one sentence (one terminal period, at the end).
    text = LINE
    assert text.strip(), "entry must not be whitespace only"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    text.encode("utf-8")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
