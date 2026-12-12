#!/usr/bin/env python3
"""Robots Moved In entry: one-line joke about robots taking over home life.

Reads entry.txt beside this script, validates it against the bounty gate
(one line, at most 240 chars, a named gadget), writes /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
LIMIT = 240


def load() -> str:
    raw = SRC.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("entry.txt must not start with a UTF-8 BOM")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("entry.txt must not end with a newline")
    return raw.decode("utf-8")


def validate(line: str) -> list[str]:
    bad = []
    if "\n" in line or "\r" in line:
        bad.append("must be a single line")
    if line != line.strip() or "  " in line:
        bad.append("no leading, trailing or double spaces")
    if not 1 <= len(line) <= LIMIT:
        bad.append(f"must be 1-{LIMIT} chars, got {len(line)}")
    if not line.endswith("."):
        bad.append("the joke must end with a period")
    low = line.lower()
    if "robot" not in low:
        bad.append("the joke must name a robot")
    gadgets = ("vacuum", "kettle", "fridge", "thermostat", "doorbell")
    if not any(gadget in low for gadget in gadgets):
        bad.append("the takeover needs a specific household gadget")
    if len(line.split()) < 8:
        bad.append("too short to set up and land a turn")
    if "\t" in line:
        bad.append("must not contain tabs")
    words = low.split()
    if any(a == b for a, b in zip(words, words[1:])):
        bad.append("must not repeat a word back to back")
    return bad


def report(line: str) -> None:
    words = len(line.split())
    print(f"joke ok: {len(line)}/{LIMIT} chars, {words} words, takeover noted")


def main() -> int:
    line = load()
    problems = validate(line)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    report(line)
    print(f"wrote {len(line)} chars to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
