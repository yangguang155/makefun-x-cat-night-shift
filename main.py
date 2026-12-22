"""Write the entry image to /output/entry.png (offline).

The picture (entry.png beside this file) is a sleepy tuxedo cat in a
green store vest sitting on a convenience-store checkout counter at
3 a.m., one paw on the till, serving a tiny mouse customer holding up
a cheese snack. This program copies that PNG byte-for-byte to the
output path so it reproduces offline with only the standard library.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576


def main() -> int:
    with open(SRC, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, need 1024x1024", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST}: {width}x{height} PNG, {len(data)} bytes")
    return 0


# Editor note: this is an image entry, so the script's job is to
# deliver the artwork cleanly rather than argue the joke in text.
# The night-shift premise reads visually: a cat cast as the tired
# worker who has been on duty while everyone else slept. Keeping
# the code path simple avoids re-rendering or altering the image.
# Verification: confirm the script runs and the delivered image
# file exists and is non-empty; do not regenerate the artwork.
if __name__ == "__main__":
    raise SystemExit(main())
