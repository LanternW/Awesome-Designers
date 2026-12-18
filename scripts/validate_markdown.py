#!/usr/bin/env python3
"""Check the catalogue for duplicate headings and repeated resource URLs."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


def main():
    text = README.read_text(encoding="utf-8")
    errors = []
    headings = set()
    for number, line in enumerate(text.splitlines(), 1):
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            heading = match.group(1).strip().casefold()
            if heading in headings:
                errors.append("README.md:{}: duplicate heading: {}".format(number, heading))
            headings.add(heading)

    seen = {}
    for number, line in enumerate(text.splitlines(), 1):
        for target in re.findall(r"\]\((https?://[^)]+)\)", line):
            if target in seen:
                errors.append(
                    "README.md:{}: repeated resource URL (first listed on line {}): {}".format(
                        number, seen[target], target
                    )
                )
            else:
                seen[target] = number

    if errors:
        print("\n".join(errors))
        print("\n{} issue(s) found.".format(len(errors)))
        return 1

    print(
        "README check passed: {} unique external links and no repeated headings.".format(
            len(seen)
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
