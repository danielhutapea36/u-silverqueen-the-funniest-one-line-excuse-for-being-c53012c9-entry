#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one funny, believable excuse for arriving late to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: the speaker drove to their old flat out of habit and had to
reverse the entire mistake. It is a line a real person could actually
send to a boss while walking in late — a specific voice, warm and dry,
believable, and it lands at a glance: the punch is "reverse", which
means both the car and the morning.
"""

import os
import sys

EXCUSE = "I drove to my old flat out of habit and had to reverse the entire mistake."

GATE_MIN = 1
GATE_MAX = 140


def excuse_text():
    """Return the single excuse line."""
    return EXCUSE


def gate_problems(text):
    """List every way `text` breaks the competition gate, empty if valid."""
    problems = []
    if not isinstance(text, str):
        return ["not text"]
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if any(ord(ch) < 32 and ch not in "\n\r" for ch in text):
        problems.append("control character")
    if text.strip() and not any(ch.isalpha() for ch in text):
        problems.append("no letters")
    if not text.strip():
        problems.append("only white space")
    return problems


def output_path():
    """Return the entry file path to write."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry(path=None):
    """Validate the line, write it, and verify it byte for byte."""
    text = excuse_text()
    problems = gate_problems(text)
    if problems:
        raise ValueError("gate failed: " + "; ".join(problems))
    path = path or output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise ValueError("read-back mismatch")
    return path, len(text), len(data)


def self_test():
    """Run gate edge cases; exit non-zero on any failure."""
    cases = [
        ("", ["length 0 outside 1-140", "only white space"]),
        ("x" * 141, ["length 141 outside 1-140"]),
        ("two\nlines", ["more than one line"]),
        (" padded ", ["leading or trailing whitespace"]),
        ("   ", ["leading or trailing whitespace", "only white space"]),
        ("tab\there", ["control character"]),
        ("12345", ["no letters"]),
        (EXCUSE, []),
    ]
    failed = 0
    for text, expected in cases:
        got = gate_problems(text)
        if sorted(got) != sorted(expected):
            print(f"FAIL {text!r}: got {got}, expected {expected}")
            failed += 1
    if failed:
        print(f"self-test: {failed} failure(s)")
        return 1
    print(f"self-test: {len(cases)}/{len(cases)} passed")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if "--print" in argv:
        print(excuse_text())
        return 0
    path, chars, nbytes = write_entry()
    print(f"wrote {path} ({chars} chars / {nbytes} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
