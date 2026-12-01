"""Pitch a Game in One Line - entry writer.

Writes one original one-line game pitch to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR/entry.txt when set). Python 3.13 standard library only.
The output is written directly to its final path (no temp file) and made
readable by any user, so the grader can read it as another user.
"""

import os

ENTRY = (
    "In SPARE PARTS, you are the spare heart in a robot hospital, and every "
    "patient you refuse to power dies \u2014 choose who gets to wake up."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify(text: str) -> None:
    """Gate check: UTF-8 text, 1-140 characters, one line, no edge whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    text.encode("utf-8")


def verify_written(path: str, expected: str) -> None:
    """Re-read the written file and confirm exact content and mode 0644."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("written entry does not match the expected text")
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError(f"written entry mode is {oct(mode)}, expected 0o644")


def main() -> None:
    verify(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    verify_written(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
