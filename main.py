"""A birthday excuse, delivered as a file.

One fixed sentence, written once, byte for byte the same on every run.
No arguments and no environment input beyond an optional output-folder
override for local tests.
"""

import os
from pathlib import Path


# Final excuse: three reminders, each dismissed with total confidence.
EXCUSE = (
    "I set three reminders for your birthday and dismissed all three "
    "with the confidence of someone who had already handled it."
)


def destination() -> Path:
    """Where the grader expects the entry text to appear."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200  # gate: at most 200 characters
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE, encoding="utf-8")  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
