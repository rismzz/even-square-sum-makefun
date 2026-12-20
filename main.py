#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum.

Grader contract (program/v1): each test is the single file /input/<id>.in;
the answer goes to /output/<id>.out with the same id. stdin is closed and
stdout is ignored.

Input: exactly one line of decimal integers separated by single spaces,
LF-terminated; 1..500,000 integers, each up to 1,000 digits (may be
negative). Task: sum of squares of the EVEN integers only (negative evens
count, their squares are positive; odds are ignored).
Output: one decimal line + LF, no sign, no leading zeros.

Strategy: read the raw bytes, split on whitespace, and test parity from
the token's last byte (the final decimal digit) BEFORE converting. Odd
tokens never pay for int(); even tokens are converted once, squared, and
accumulated into a Python big-int total (answer up to ~2,006 digits).
"""

import os
import sys

# int<->str digit cap: inputs are <=1,000 digits and the answer <=2,006,
# both under the default 4,300 cap, but raise it defensively anyway.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100000)


def solve(data: bytes) -> int:
    total = 0
    to_int = int  # local binding: up to 500k conversions in the hot loop
    # bytes.split() handles the single-space separators and trailing LF.
    for tok in data.split():
        # Last byte is the final digit character; b'0'..b'9' are 48..57,
        # so parity of the byte equals parity of the digit. Checking it
        # first means odd tokens (roughly half) skip int() entirely,
        # which matters most for 1,000-digit tokens.
        if tok[-1] & 1:
            continue  # odd -> ignored, no int() paid
        n = to_int(tok)
        total += n * n
    return total


def main() -> int:
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    inputs = [n for n in names if n.endswith(".in")]
    if not inputs:
        # Spec guarantees exactly one input file; if absent there is no
        # id to answer under, so exit cleanly without writing anything.
        return 0
    os.makedirs("/output", exist_ok=True)
    for name in inputs:
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        answer = solve(data)
        out_path = os.path.join("/output", name[:-3] + ".out")
        with open(out_path, "wb") as f:
            f.write(str(answer).encode("ascii"))
            f.write(b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
