"""Cutest Cat Picture Showdown entry.

Writes the pre-rendered AI-generated kitten picture to the output
directory. The picture itself is shipped in this repository as
entry.png; this program only copies it to the location the grader
expects, using the standard library alone so it runs in the grader's
minimal sandbox.

Before copying, the picture is checked to be a real PNG of the
required 1024x1024 size; after copying, the copy is confirmed to be
byte-identical to the source before the program reports success.
"""

import hashlib
import os
import shutil
import struct
import sys

ENTRY_FILENAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate_png(path: str) -> int:
    """Check the file is a PNG of the required size; 0 on success."""
    try:
        with open(path, "rb") as handle:
            header = handle.read(33)
    except OSError as exc:
        return fail(f"cannot read {path}: {exc}")
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        return fail(f"{path} is not a PNG file (bad signature)")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        return fail(f"{path} is not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", header[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        return fail(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return 0


def file_digest(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY_FILENAME)
    destination = os.path.join(output_dir, ENTRY_FILENAME)

    checked = validate_png(source)
    if checked != 0:
        return checked

    try:
        shutil.copyfile(source, destination)
    except OSError as exc:
        return fail(f"cannot write {destination}: {exc}")

    if os.path.getsize(destination) != os.path.getsize(source):
        return fail("copied file size does not match the source")
    if file_digest(destination) != file_digest(source):
        return fail("copied file sha256 does not match the source")
    return 0


if __name__ == "__main__":
    sys.exit(main())
