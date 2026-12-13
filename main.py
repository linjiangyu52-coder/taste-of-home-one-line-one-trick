#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to /output/entry.txt: a named dish and
the single trick that makes it taste like home. The trick here is
the amber rock-sugar caramel plus Shaoxing splashed round the wok's
edge so it sizzles instead of stewing; the proof it tastes of home
is Dad, who has to test three pieces before it reaches the table.
"""

import os
from pathlib import Path

LINE = (
    "Mum's red-braised pork: melt rock sugar to dark amber, sear belly "
    "till glossy, splash Shaoxing round the wok's edge, simmer till it "
    "wobbles — Dad tests three pieces, checking the salt."
)


def output_path() -> Path:
    """Where the grader reads the entry; overridable for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def check(line: str) -> None:
    """The gate: UTF-8 text, 1-200 characters, one line, not blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8


def main() -> None:
    check(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError(f"read-back mismatch: {written!r} != {LINE!r}")
    check(written)
    print(f"wrote {len(LINE)} characters to {path}: {LINE}")


if __name__ == "__main__":
    main()
