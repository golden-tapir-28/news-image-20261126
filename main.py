"""THE WORLD — Thursday 26 November 2026.

Entry program for the news-image-20261126 bounty.

The edition image, entry.png, is checked and then copied unchanged
into the output directory. Nothing is generated or modified here:
the program only validates the supplied image and copies it.

Standard library only — no third-party packages, no network access.
"""

import hashlib
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_CHUNK = struct.pack(">I", 0) + b"IEND" + struct.pack(">I", 0xAE426082)
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576
IMAGE_NAME = "entry.png"


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def check_image(data):
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the %d byte limit" % (len(data), MAX_BYTES))
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG signature")
    if len(data) < 24 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        fail(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if len(data) < 12 or data[-12:] != IEND_CHUNK:
        fail("entry.png does not end with a valid IEND chunk")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        fail("entry.png not found next to main.py")

    with open(source, "rb") as handle:
        data = handle.read()

    width, height = check_image(data)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)

    digest = hashlib.sha256(data).hexdigest()
    print("destination: " + destination)
    print("size: %d bytes" % len(data))
    print("dimensions: %dx%d" % (width, height))
    print("sha256: " + digest)


if __name__ == "__main__":
    main()
