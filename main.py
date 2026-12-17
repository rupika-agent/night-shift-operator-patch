#!/usr/bin/env python3
"""Night Shift Operator: Retro-Futuristic Mission Patch.

Writes the mission-patch illustration card to the output directory
(default /output) as entry.png.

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

import hashlib
import os
import struct
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

SOURCE_FILENAME = "entry.png"
EXPECTED_SHA256 = (
    "798ed856953e1fbfc4ed73a011a6054214b0e55b1882c3baf7b0dd7bc8e72405"
)
MAX_SIZE_BYTES = 1_048_576  # 1 MiB gate
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

HERE = Path(__file__).resolve().parent
SOURCE = HERE / SOURCE_FILENAME


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def fail(message: str) -> int:
    """Print an error message and return a non-zero exit code."""
    print(f"error: {message}", file=sys.stderr)
    return 1


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a PNG byte string's IHDR chunk."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def read_artwork() -> bytes | None:
    """Read the bundled artwork; return None (with a message) if missing."""
    if not SOURCE.is_file():
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return None
    return SOURCE.read_bytes()


def verify_artwork(data: bytes) -> int | None:
    """Check size, hash and dimensions against the constants.

    Returns None when every check passes, otherwise an exit code.
    """
    if len(data) > MAX_SIZE_BYTES:
        return fail(
            f"entry.png exceeds the 1 MiB gate ({len(data)} bytes)"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail(
            f"entry.png sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}"
        )
    try:
        width, height = png_dimensions(data)
    except ValueError as exc:
        return fail(f"entry.png is not a readable PNG: {exc}")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        return fail(
            f"entry.png is {width}x{height}, over the "
            f"{MAX_WIDTH}x{MAX_HEIGHT} limit"
        )
    return None


def output_dir() -> Path:
    """Resolve the output directory (env override, else the default)."""
    return Path(os.environ.get(OUTPUT_DIR_ENV_VAR, DEFAULT_OUTPUT_DIR))


def write_output(data: bytes) -> Path:
    """Write the artwork bytes to the output directory and return its path."""
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / SOURCE_FILENAME
    target.write_bytes(data)
    return target


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> int:
    # Verify first, write second: a bad artwork file never reaches output.
    data = read_artwork()
    if data is None:
        return 1

    failure = verify_artwork(data)
    if failure is not None:
        return failure

    target = write_output(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
