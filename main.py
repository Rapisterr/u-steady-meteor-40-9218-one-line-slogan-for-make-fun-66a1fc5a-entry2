"""Print the one-line slogan for make.fun, exactly as written in entry.txt.

Print-only runner: it reads the line from the file next to this script
and writes it to stdout byte for byte. It performs no file writes and no
network calls, so every run produces byte-identical output.
"""

import sys
from pathlib import Path


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
