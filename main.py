#!/usr/bin/env python3
"""Cat Review v3 — make.fun entry.

Writes the chosen one-line cat review to /output/entry.txt.
Best-version evolution of v2: keeps the winning shape (the cat reviews
an owner's pricey purchase, then a second beat twists the verdict) and
swaps in a fresh purchase — a $200 self-cleaning litter robot that logs
every visit, so the reviewer takes his privacy to the ficus instead.
Stdlib only, no network, deterministic.
"""

import os

# The review is built in three beats, mirroring the v2 shape:
# (1) the purchase — a pricey gadget the owner bought for the cat;
# (2) the verdict — the cat notes what the gadget actually does;
# (3) the twist — the cat's dry workaround, a concrete picture.
PURCHASE = "Installed a $200 self-cleaning litter robot. "
VERDICT = "It logs my visits; "
TWIST = "I now pee in the ficus for privacy."

TEXT = PURCHASE + VERDICT + TWIST


def validate(text):
    """Gate mirror: UTF-8 text, 1-120 chars, no newline inside."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry length out of range: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the entry output path; /output by default."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(TEXT)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
