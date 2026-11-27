"""Reject unresolved CV placeholders before exporting a text source."""

import argparse
from pathlib import Path
import re
import sys
import unicodedata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="Final CV text sources")
    args = parser.parse_args()

    failed = False
    for path in args.files:
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
            continue

        for line_number, line in enumerate(content.splitlines(), start=1):
            normalized_line = unicodedata.normalize("NFKC", line)
            if re.search(r"⟦|⟧|\brequired\s*:", normalized_line, re.IGNORECASE):
                print(f"{path}:{line_number}: unresolved placeholder", file=sys.stderr)
                failed = True

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
