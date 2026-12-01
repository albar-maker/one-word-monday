"""One Word Monday — make.fun bounty entry.

Prints the one-word entry that sums up the author's Monday.
The entry text is kept as a constant, and — when an ``entry.txt``
file sits next to this script — it is read from that file instead,
so the printed word always matches the submitted entry exactly.
"""

from __future__ import annotations

import os
import sys


# The submitted entry: one word that sums up Monday.
ENTRY = "Unpaused"

# Name of the optional sidecar file holding the entry text.
ENTRY_FILE = "entry.txt"


def _entry_file_path() -> str:
    """Return the path of ``entry.txt`` next to this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_FILE)


def load_entry() -> str:
    """Return the entry text.

    Prefer the contents of ``entry.txt`` when it exists and is
    non-empty; otherwise fall back to the ``ENTRY`` constant.
    """
    path = _entry_file_path()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except (OSError, UnicodeDecodeError):
        return ENTRY
    return text if text else ENTRY


def main() -> int:
    """Print the entry to stdout and exit successfully."""
    print(load_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
