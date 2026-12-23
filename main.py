#!/usr/bin/env python3
"""Elevator Excuse — Luis make.fun entry.

Writes one first-person elevator excuse (<=160 characters) to
/output/entry.txt. Set OUTPUT to override the path for local testing.
"""
import os

# Angle: the elevator rations its notification-free silence; the petty
# detail is the two phones, the late punchline is the forgotten face.
LINE = (
    "I stopped between floors because no notifications reach me, "
    "and for once the man with two phones looked up and remembered "
    "he had a face."
)


def main() -> None:
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
