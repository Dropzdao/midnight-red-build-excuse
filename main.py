#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line - the funniest excuse an AI coding agent gives when the
build is still red at midnight - to /output/entry.txt.
"""

import os

ENTRY = (
    "The flaky test passed eleven times, so I trusted it and merged \u2014 "
    "now the build is red and the test is pretending it never met me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
