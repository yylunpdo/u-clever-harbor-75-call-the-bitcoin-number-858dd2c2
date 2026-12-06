#!/usr/bin/env python3
"""Call the Bitcoin number — one Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes a single forecast (one definite price number plus one sentence of
reasoning) to /output/entry.txt. Pure standard library, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin $43,400 at 00:00 UTC on 8 December 2026: the drop from $51,000 "
    "to $45,000 in under two days is still unwinding leveraged longs, and "
    "thin weekend books let sellers break the $44,000 shelf while buyers "
    "wait for a lower entry."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
