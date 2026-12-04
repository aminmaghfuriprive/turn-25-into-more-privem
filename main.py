#!/usr/bin/env python3
"""Turn $25 into more in 7 days — one-line entry writer.

Writes the v2 one-line plan to /output/entry.txt, exactly as-is,
UTF-8, with no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "Spend $25 on bucket, sponge, soap and towels; "
    "wash neighbours' cars at $15 each from Monday, 2 a day, "
    "target $180 by Sunday; if no takers by Tuesday, "
    "drop to $10 and wash 3 a day."
)


def main() -> int:
    # Fallback priced so the $180 target still holds: 3 washes a day
    # at $10 across the remaining six days equals $180.
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
