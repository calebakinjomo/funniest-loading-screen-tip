#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life.

Entry for the make.fun bounty "Funniest Loading Screen Tip for Real
Life Wins": a single sentence of at most 25 words, written to
/output/entry.txt (or $OUTPUT_PATH when set, for local simulation).
"""

import os

TIP = (
    "Tip: Buy a plunger before you need one; afterwards, "
    "it's not shopping, it's a hostage negotiation."
)


def check_tip(tip: str) -> None:
    """Fail loudly rather than submit a tip outside the gate.

    The gate counts UTF-8 bytes as well as characters, so both are
    checked; a tip padded with whitespace or split over lines would
    also change the submitted bytes, so those fail here too.
    """
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip is {len(tip)} characters, gate is 1-160")
    encoded = tip.encode("utf-8")
    if not 1 <= len(encoded) <= 160:
        raise ValueError(f"tip is {len(encoded)} UTF-8 bytes, gate is 1-160")
    if len(tip.split()) > 25:
        raise ValueError(f"tip is {len(tip.split())} words, limit is 25")
    if tip != tip.strip() or "\n" in tip or "\r" in tip:
        raise ValueError("tip must be one line with no surrounding whitespace")
    if any(mark in tip for mark in "!?"):
        raise ValueError("tip must be a single declarative sentence")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a period")


def main() -> None:
    check_tip(TIP)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    # Write raw bytes so the entry is byte-identical on every run and
    # platform: exactly the tip, UTF-8, no trailing newline added.
    with open(output_path, "wb") as handle:
        handle.write(TIP.encode("utf-8"))


if __name__ == "__main__":
    main()
