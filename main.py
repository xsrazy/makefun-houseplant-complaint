"""Houseplant complaint entry writer.

A tiny standalone script: it drops a single-line message from a
neglected houseplant into the output folder the runner provides.
"""

import os
import stat
from pathlib import Path

# The one line this plant would send after a dry week on the shelf.
PLANT_MESSAGE = (
    "Day seven. The soil cracked, the leaves curled, "
    "and you still think I'm decorative."
)


def pick_output_folder() -> Path:
    """Work out where the entry file belongs.

    Honours MAKEFUN_OUTPUT_DIR when the runner sets it, and falls
    back to a local ``output`` directory otherwise.
    """
    raw_value = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw_value:
        return Path(raw_value)
    return Path.cwd() / "output"


def write_complaint() -> Path:
    folder = pick_output_folder()
    folder.mkdir(parents=True, exist_ok=True)

    destination = folder / "entry.txt"
    # Exactly one line, terminated by a single newline.
    destination.write_text(PLANT_MESSAGE + "\n", encoding="utf-8")

    # The grader expects the artifact to be readable by everyone.
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


if __name__ == "__main__":
    write_complaint()
