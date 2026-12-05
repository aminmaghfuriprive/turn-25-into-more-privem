#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — entrypoint (v3 compression).

Writes the v3 one-line plan to /output/entry.txt, exactly as-is, with no
trailing newline. Deterministic: no random, no clock, no network.
"""
import os
from pathlib import Path

ENTRY = "Spend $25: shears $15, gloves $4, bags $6. Trim neighbours' hedges $30 each, 2 a day Monday-Friday, $300 by Friday; if none by Tuesday, $25 each, 2 a day Tue-Sun."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {target}")

if __name__ == "__main__":
    main()
