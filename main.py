#!/usr/bin/env python3
"""Midnight Red Build entry: writes one line to /output/entry.txt — the
funniest excuse an AI coding agent gives when the build is still red
at midnight. The sealed gate needs 1-180 UTF-8 characters, one line.

The joke: the agent blames its own 11:58 PM commit for renaming the one
variable the flaky test had "already married" — the failing build itself
is the punchline, told in the agent's own voice, with concrete midnight
details (the flaky test, the last commit, the red badge at midnight) and
a twist that lands on first read: it is not fixing code, it is filing
for divorce. Distinctive on purpose: no stock excuse ("works on my
machine", "it passed locally") — the marriage/divorce turn is specific
enough that no other entrant is likely to write the same line.
"""

import os

ENTRY = (
    "At midnight the build turned red because my 11:58 PM commit renamed "
    "the one variable the flaky test had already married \u2014 I am not "
    "fixing code, I am filing for divorce."
)

OUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in text
    text.encode("utf-8")
    for path in OUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            print(f"wrote {path}: {len(text)} chars")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
