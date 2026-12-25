#!/usr/bin/env python3
"""Print one short text from an empty desk mug at 3 PM."""

import os
from pathlib import Path

MESSAGE = (
    "3 PM check-in from your mug: I'm empty, you're fading, and we're both "
    "pretending this is sustainable. Refill me and let's lie better."
)


def main() -> None:
    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        output_path = Path(output_dir) / "entry.txt"
        output_path.write_text(MESSAGE + "\n", encoding="utf-8")
        output_path.chmod(0o644)


if __name__ == "__main__":
    main()
