#!/usr/bin/env python3
"""Keystroke-Level Model estimate of the time a task takes.

Usage:
    python3 klm.py "M P BB P BB"
    python3 klm.py "M P BB P BB vs M K K"
    python3 klm.py "H M 4K R1.5" --k 0.28

Operators (Card, Moran & Newell, 1980; B from Kieras's later guide to the
model, since the 1980 paper counts a mouse button press as K):
    K   keystroke or button press on the keyboard   0.20 s (change with --k)
    P   point with a mouse to a target               1.10 s
    B   mouse button press or release                0.10 s (a click is BB)
    H   move hands between keyboard and mouse        0.40 s
    M   mental preparation                           1.35 s
    R   system response the user waits for; write the seconds after it: R1.5

A number in front repeats the next operator: 4K is K K K K. Operators may be
written next to each other (BB) or separated by spaces, commas or plus signs.
Two sequences separated by " vs " are both estimated and compared.

--k sets the time of one keystroke: 0.20 s is an average skilled typist,
0.28 s an average non-secretary typist, 1.20 s a poor typist.

The result is an estimate for a skilled user who makes no errors. It does not
model learning, errors or fatigue, and it is not a measurement.

Exit status: 0 on success, 2 when a sequence cannot be read.
"""

import argparse
import re
import sys

TIMES = {"K": 0.20, "P": 1.10, "B": 0.10, "H": 0.40, "M": 1.35}
ORDER = ["M", "H", "P", "B", "K", "R"]
TOKEN_RE = re.compile(r"(\d+)?(?:([KPBHM])|R(\d+(?:\.\d+)?|\.\d+)?)", re.IGNORECASE)
NOTE = "Estimate for a skilled user making no errors (Card, Moran & Newell, 1980). Not a measurement."


def fail(message):
    print("klm.py: " + message, file=sys.stderr)
    sys.exit(2)


def parse(sequence):
    """Return a list of (operator, seconds) in the order written."""
    steps = []
    chunks = [chunk for chunk in re.split(r"[\s,+]+", sequence.strip()) if chunk]
    if not chunks:
        fail("the sequence is empty")
    for chunk in chunks:
        position = 0
        while position < len(chunk):
            match = TOKEN_RE.match(chunk, position)
            if not match or match.end() == position:
                fail("cannot read %r in %r; operators are K, P, B, H, M and R<seconds>"
                     % (chunk[position:], sequence.strip()))
            digits = match.group(1) or "1"
            if len(digits) > 4:
                fail("a repeat count above 9999 in %r" % chunk[:40])
            count = int(digits)
            if count == 0:
                fail("a repeat count of 0 in %r" % chunk)
            if match.group(2):
                operator = match.group(2).upper()
                seconds = TIMES[operator]
            else:
                if match.group(3) is None:
                    fail("R needs the seconds the user waits, as in R1.5 (in %r)" % chunk)
                operator = "R"
                if len(match.group(3)) > 12:
                    fail("the seconds after R are too long in %r" % chunk[:40])
                seconds = float(match.group(3))
            steps.extend([(operator, seconds)] * count)
            position = match.end()
    return steps


def report(sequence):
    steps = parse(sequence)
    print(" ".join(op if op != "R" else "R%g" % sec for op, sec in steps))
    for operator in ORDER:
        mine = [seconds for op, seconds in steps if op == operator]
        if not mine:
            continue
        if operator == "R":
            print("  R  %2d x (as given)       = %5.2f s" % (len(mine), sum(mine)))
        else:
            print("  %s  %2d x %.2f s            = %5.2f s" % (operator, len(mine), mine[0], sum(mine)))
    total = sum(seconds for _, seconds in steps)
    print("  total                     = %5.2f s" % total)
    return total


def main():
    parser = argparse.ArgumentParser(
        description="Keystroke-Level Model estimate of task time.",
        epilog='Example: klm.py "M P BB P BB vs M K K"')
    parser.add_argument("sequence", nargs="+",
                        help='operators, for example "M P BB P BB"; two sequences separated by " vs "')
    parser.add_argument("--k", type=float, default=TIMES["K"], metavar="SECONDS",
                        help="time of one keystroke (default 0.20; 0.28 for an average non-secretary typist)")
    args = parser.parse_args()
    if not args.k > 0:
        fail("--k must be above 0")
    TIMES["K"] = args.k

    parts = re.split(r"\s+vs\.?\s+", " ".join(args.sequence).strip(), flags=re.IGNORECASE)
    if len(parts) > 2:
        fail('compare two sequences at a time: "A vs B"')
    totals = []
    for part in parts:
        totals.append(report(part))
        print()
    if len(totals) == 2:
        first, second = totals
        difference = first - second
        if abs(difference) < 0.005:
            print("Difference: none (both %.2f s)" % first)
        else:
            which = "second" if difference > 0 else "first"
            slower = max(first, second)
            print("Difference: the %s is %.2f s shorter (%.0f%% of the longer one)"
                  % (which, abs(difference), 100.0 * abs(difference) / slower))
    print(NOTE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
