#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single sales line (at most 199 characters) to /output/entry.txt.

The line: dawn has been the vampire's deadline for centuries, so SPF 50
is pitched as the thing that turns that deadline into a snooze button —
a sharp twist on the vampire's actual problem (daylight means death),
not a coffin, mirror or garlic joke, and it ends with a direct buy.
"""

import os

# The one line: sunscreen (SPF 50) and vampire both unmistakable,
# one breath, and it closes with the purchase.
ENTRY_LINE = (
    "Dawn has been your deadline for 600 years — "
    "SPF 50 turns it into a snooze button. "
    "Buy the bottle, vampire; the sun is finally negotiable."
)


def main() -> None:
    """Write the entry line to /output/entry.txt (OUTPUT_DIR overrides)."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(f"Wrote {len(ENTRY_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
