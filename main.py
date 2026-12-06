#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes a single line of at most 280 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): exactly
what the entrant would spend their last $100 on and why.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "I'd buy my daughter the $100 Lego set she's circled in red pen "
    "for six months, because her face when the box opens is the only "
    "investment that's never lost money."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
