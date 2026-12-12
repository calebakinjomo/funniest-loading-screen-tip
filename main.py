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
    """Fail loudly rather than submit a tip outside the gate."""
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip is {len(tip)} characters, gate is 1-160")
    if len(tip.split()) > 25:
        raise ValueError(f"tip is {len(tip.split())} words, limit is 25")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a period")


def main() -> None:
    check_tip(TIP)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
