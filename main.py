# SPDX-License-Identifier: MIT
"""One line from a houseplant that has given up.

Writes the entry line to entry.txt in the output directory the
grader provides (MAKEFUN_OUTPUT_DIR, defaulting to /output).
"""

import os
from pathlib import Path

LINE = (
    "You've apologized to me 31 times and watered me 4. "
    "I accept the apology — keep the water, I'm done."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
