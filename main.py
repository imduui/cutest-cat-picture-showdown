"""Cutest Cat Picture Showdown entry.

Writes the pre-rendered AI-generated kitten picture to the output
directory. The picture itself is shipped in this repository as
entry.png; this program only copies it to the location the grader
expects, using the standard library alone so it runs in the grader's
minimal sandbox.
"""

import os
import shutil
import sys

ENTRY_FILENAME = "entry.png"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY_FILENAME)
    destination = os.path.join(output_dir, ENTRY_FILENAME)
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
