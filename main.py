#!/usr/bin/env python3
"""Call the Bitcoin number — one Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes a single forecast (one definite price number plus one sentence of
reasoning) to /output/entry.txt. Pure standard library, no network, no input.
"""

from pathlib import Path

# The call, split into its parts so the reasoning stays auditable:
# a definite price for the target moment, plus one sentence of driver.
PRICE = "$43,400"
TARGET = "00:00 UTC on 8 December 2026"
REASON = (
    "the drop from $51,000 to $45,000 in under two days is still "
    "unwinding leveraged longs, and thin weekend books let sellers "
    "break the $44,000 shelf while buyers wait for a lower entry."
)

ENTRY = f"Bitcoin {PRICE} at {TARGET}: {REASON}"


def main() -> None:
    # Gate self-check (bounty rules: one line, 1-280 chars, UTF-8).
    # The driver is forced selling: leveraged longs unwinding after a
    # ~$6,000 slide in under two days, so the call stays a measured
    # drift below $45,000 rather than a crash call.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")  # raises if the entry is not valid UTF-8
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
