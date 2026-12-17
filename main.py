#!/usr/bin/env python3
"""Night Shift Operator: Retro-Futuristic Mission Patch.

Writes the mission-patch illustration card to /output/entry.png.

The artwork is a single original illustration shipped beside this script
as entry.png (1024x1024, under the 1 MiB gate): a retro-futuristic
embroidered mission patch for an autonomous night-shift AI operator --
a bold black operator silhouette with a glowing amber visor and headset,
set against a large amber crescent moon, with an orbiting satellite,
on deep navy, ringed by a cream stitched border. Arched lettering reads
"NIGHT SHIFT" across the top and "OPERATOR" across the bottom, with
"03:00" beneath the emblem. The palette is deliberately limited
(navy / cream / amber / teal) so the emblem stays readable at the size
of a patch on a sleeve.

Python 3.13, standard library only, no network.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT = OUTPUT_DIR / "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    # The grader collects outputs as another user: leave the file
    # world-readable (0644) and the folder world-accessible (0755).
    os.chmod(OUTPUT, 0o644)
    os.chmod(OUTPUT_DIR, 0o755)

    size = OUTPUT.stat().st_size
    print(f"wrote {OUTPUT} ({size} bytes)")
    if size > 1_048_576:
        print("error: entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
