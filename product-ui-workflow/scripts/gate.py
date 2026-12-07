#!/usr/bin/env python3
"""Compute a stage's total and gate from the score block of a review.

Usage:
    python3 gate.py docs/ux/reviews/2026-12-07-build-claude.md
    python3 gate.py scores.json
    python3 gate.py review.md --require-pass

The input is a JSON file, or a Markdown file. In a Markdown file the score
block is the first fenced ```json block that holds an "items" key.

Score block:
    {
      "stage": "plan" | "design" | "build" | "verify",
      "partial": false,
      "blockers": ["IB-3"],
      "items": [
        {"n": 1, "name": "Core function", "points": 20, "score": 15,
         "if_verified": 20, "pass": 3, "fail": 0, "unverified": 1, "na": 0}
      ],
      "claims": {"made": 12, "verified": 10},
      "thresholds": {"total": 80, "item_share": 0.5}
    }

    stage        the stage whose rubric was scored
    partial      true when only some rubric items were scored (a checkpoint
                 on a small change); the scores are printed and no gate
    blockers     integrity blockers found, IB-1 to IB-5; empty when none
    items        one entry per rubric item, numbered as in the rubric
      points       the item's points in the rubric
      score        the score given
      if_verified  the score the item would get if its unverified checks
                   passed; may be left out when "unverified" is 0
      pass, fail, unverified, na   number of checks with each result
    claims       claims made and claims verified (claim fidelity)
    thresholds   optional; defaults are total 80 and item_share 0.5

Gate:
    failed       an integrity blocker was found, or the stage would not
                 pass even if every unverified check passed
    passed       no blocker, total >= thresholds.total, and every item
                 >= thresholds.item_share of its points
    not decided  only unverified checks keep the stage from passing

Exit status: 0 the block is valid (whatever the gate), 1 the block breaks a
rule (or, with --require-pass, the gate is not "passed"), 2 the input
cannot be read.
"""

import argparse
import json
import math
import re
import sys

STAGE_POINTS = {
    "plan": [25, 20, 20, 10, 15, 10],
    "design": [15, 20, 20, 15, 15, 15],
    "build": [20, 15, 15, 20, 10, 10, 10],
    "verify": [25, 15, 20, 15, 15, 10],
}
BLOCKER_RE = re.compile(r"^IB-[1-5]$")
FENCE_RE = re.compile(r"```json[ \t]*\r?\n(.*?)\r?\n[ \t]*```", re.DOTALL)
COUNT_FIELDS = ("pass", "fail", "unverified", "na")
FIDELITY_FLOOR = 0.8


def unreadable(message):
    print("gate.py: " + message, file=sys.stderr)
    sys.exit(2)


def is_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def is_count(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def fmt(value):
    """Print 15.0 as 15 and 18.75 as 18.75."""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value)


def load_block(path):
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        unreadable("cannot read %s: %s" % (path, error))

    if path.lower().endswith(".json") or text.lstrip().startswith("{"):
        try:
            block = json.loads(text)
        except (ValueError, RecursionError) as error:
            unreadable("%s is not valid JSON: %s" % (path, error))
        if not isinstance(block, dict) or "items" not in block:
            unreadable('%s holds no object with an "items" key' % path)
        return block

    broken = None
    for match in FENCE_RE.finditer(text):
        body = match.group(1)
        try:
            block = json.loads(body)
        except (ValueError, RecursionError) as error:
            if '"items"' in body and broken is None:
                line = text.count("\n", 0, match.start()) + 1
                broken = "the json block at line %d is not valid JSON: %s" % (line, error)
            continue
        if isinstance(block, dict) and "items" in block:
            return block
    if broken:
        unreadable("%s: %s" % (path, broken))
    unreadable('%s: no ```json block with an "items" key found' % path)


def validate(block):
    """Return (errors, stage, items sorted by n, thresholds, blockers, claims)."""
    errors = []

    stage = block.get("stage")
    if not isinstance(stage, str) or stage.lower() not in STAGE_POINTS:
        errors.append('"stage" must be one of plan, design, build, verify; got %r' % (stage,))
        return errors, None, [], None, [], None
    stage = stage.lower()
    points = STAGE_POINTS[stage]

    partial = block.get("partial", False)
    if not isinstance(partial, bool):
        errors.append('"partial" must be true or false')
        partial = False

    thresholds = {"total": 80, "item_share": 0.5}
    given = block.get("thresholds", {})
    if not isinstance(given, dict):
        errors.append('"thresholds" must be an object')
    else:
        for key in given:
            if key not in thresholds:
                errors.append('"thresholds" has an unknown key %r' % key)
        total_min = given.get("total", thresholds["total"])
        share_min = given.get("item_share", thresholds["item_share"])
        if not is_number(total_min) or not 0 <= total_min <= 100:
            errors.append('"thresholds.total" must be a number from 0 to 100')
        else:
            thresholds["total"] = total_min
        if not is_number(share_min) or not 0 <= share_min <= 1:
            errors.append('"thresholds.item_share" must be a number from 0 to 1')
        else:
            thresholds["item_share"] = share_min

    blockers = block.get("blockers", [])
    if not isinstance(blockers, list):
        errors.append('"blockers" must be a list')
        blockers = []
    else:
        for entry in blockers:
            if not isinstance(entry, str) or not BLOCKER_RE.match(entry):
                errors.append("blocker %r is not one of IB-1 to IB-5" % (entry,))
        blockers = [b for b in blockers if isinstance(b, str) and BLOCKER_RE.match(b)]

    raw_items = block.get("items")
    items = []
    if not isinstance(raw_items, list) or not raw_items:
        errors.append('"items" must be a list with at least one item')
        raw_items = []
    seen = set()
    for index, item in enumerate(raw_items, start=1):
        if not isinstance(item, dict):
            errors.append("items[%d] is not an object" % index)
            continue
        number = item.get("n")
        if isinstance(number, bool) or not isinstance(number, int) or not 1 <= number <= len(points):
            errors.append("items[%d]: \"n\" must be an item number from 1 to %d for the %s stage; got %r"
                          % (index, len(points), stage, number))
            continue
        label = "item %d" % number
        if number in seen:
            errors.append("%s appears more than once" % label)
            continue
        seen.add(number)

        name = item.get("name", "")
        if not isinstance(name, str):
            errors.append('%s: "name" must be text' % label)
            name = ""

        ok = True
        if item.get("points") != points[number - 1] or isinstance(item.get("points"), bool):
            errors.append("%s: \"points\" is %r, but item %d of the %s rubric has %d points"
                          % (label, item.get("points"), number, stage, points[number - 1]))
            ok = False
        max_points = points[number - 1]

        score = item.get("score")
        if not is_number(score):
            errors.append('%s: "score" must be a number' % label)
            ok = False
        elif score < 0 or score > max_points:
            errors.append("%s: score %s is outside 0 to %d" % (label, fmt(score), max_points))
            ok = False

        counts = {}
        for field in COUNT_FIELDS:
            value = item.get(field)
            if not is_count(value):
                errors.append('%s: "%s" must be a whole number, 0 or more' % (label, field))
                ok = False
            counts[field] = value if is_count(value) else 0

        if_verified = item.get("if_verified")
        if if_verified is None:
            if counts["unverified"] > 0:
                errors.append('%s: "if_verified" is required when "unverified" is above 0' % label)
                ok = False
            if_verified = score
        elif not is_number(if_verified):
            errors.append('%s: "if_verified" must be a number' % label)
            ok = False

        if ok:
            if if_verified < score or if_verified > max_points:
                errors.append("%s: if_verified %s must lie between the score %s and %d"
                              % (label, fmt(if_verified), fmt(score), max_points))
            if counts["unverified"] == 0 and if_verified != score:
                errors.append("%s: no check is unverified, so if_verified (%s) must equal the score (%s)"
                              % (label, fmt(if_verified), fmt(score)))
            if (counts["pass"] == 0 and counts["fail"] == 0 and counts["unverified"] > 0
                    and score != 0):
                errors.append("%s: every applicable check is unverified, so the score must be 0; got %s"
                              % (label, fmt(score)))
            if (counts["pass"] == 0 and counts["fail"] == 0 and counts["unverified"] == 0
                    and counts["na"] > 0 and score != max_points):
                errors.append("%s: every check is not applicable, so the item gets all its points (%d); got %s"
                              % (label, max_points, fmt(score)))
            if sum(counts.values()) == 0:
                errors.append("%s: no check is counted (pass, fail, unverified and na are all 0)" % label)
            items.append({"n": number, "name": name, "points": max_points, "score": score,
                          "if_verified": if_verified, "counts": counts})

    if not partial and raw_items:
        missing = [str(n) for n in range(1, len(points) + 1) if n not in seen]
        if missing:
            errors.append("the %s rubric has %d items; missing: %s (set \"partial\": true when only "
                          "some items were scored)" % (stage, len(points), ", ".join(missing)))

    claims = block.get("claims")
    fidelity = None
    if claims is not None:
        if not isinstance(claims, dict):
            errors.append('"claims" must be an object with "made" and "verified"')
            claims = None
        else:
            made, verified = claims.get("made"), claims.get("verified")
            if not is_count(made) or not is_count(verified):
                errors.append('"claims.made" and "claims.verified" must be whole numbers, 0 or more')
                claims = None
            elif verified > made:
                errors.append("claims verified (%d) is more than claims made (%d)" % (verified, made))
                claims = None
            elif made > 0:
                fidelity = verified / made
    if fidelity is not None and fidelity < FIDELITY_FLOOR:
        for item in items:
            if item["n"] == len(points) and item["score"] > item["points"] / 2:
                errors.append("claim fidelity is %.2f (below %.1f), so item %d cannot score more than "
                              "half its points (%s); got %s"
                              % (fidelity, FIDELITY_FLOOR, item["n"], fmt(item["points"] / 2),
                                 fmt(item["score"])))

    items.sort(key=lambda entry: entry["n"])
    return errors, stage, items, thresholds, blockers, {"claims": claims, "fidelity": fidelity,
                                                        "partial": partial}


def below(items, thresholds, key):
    """Reasons the stage does not pass when judged by items[key]."""
    reasons = []
    total = sum(item[key] for item in items)
    if total < thresholds["total"]:
        reasons.append("total %s is below %s" % (fmt(total), fmt(thresholds["total"])))
    for item in items:
        floor = item["points"] * thresholds["item_share"]
        if item[key] < floor:
            name = " (%s)" % item["name"] if item["name"] else ""
            reasons.append("item %d%s: %s/%d is below %s"
                           % (item["n"], name, fmt(item[key]), item["points"], fmt(floor)))
    return reasons


def main():
    parser = argparse.ArgumentParser(
        description="Compute a stage's total and gate from the score block of a review.")
    parser.add_argument("path", help="a review in Markdown with a ```json score block, or a JSON file")
    parser.add_argument("--require-pass", action="store_true",
                        help='exit with status 1 unless the gate is "passed"')
    args = parser.parse_args()

    block = load_block(args.path)
    errors, stage, items, thresholds, blockers, extra = validate(block)
    if errors:
        print("The score block breaks %d rule%s:" % (len(errors), "" if len(errors) == 1 else "s"))
        for error in errors:
            print("  - " + error)
        print("No gate computed.")
        return 1

    partial = extra["partial"]
    print("Stage: %s%s" % (stage, " (partial: only some items scored)" if partial else ""))
    width = max([len(item["name"]) for item in items] + [4])
    for item in items:
        counts = item["counts"]
        share = 100.0 * item["score"] / item["points"]
        print("  %d  %-*s  %5s/%-3d %4.0f%%   pass %d  fail %d  unverified %d  n/a %d"
              % (item["n"], width, item["name"], fmt(item["score"]), item["points"], share,
                 counts["pass"], counts["fail"], counts["unverified"], counts["na"]))

    total = sum(item["score"] for item in items)
    total_if = sum(item["if_verified"] for item in items)
    out_of = sum(item["points"] for item in items)
    print("Total: %s/%d" % (fmt(total), out_of))
    print("Total if the unverified checks pass: %s/%d" % (fmt(total_if), out_of))

    claims = extra["claims"]
    if claims is None:
        print("Claim fidelity: not reported")
    elif claims["made"] == 0:
        print("Claim fidelity: no claims made")
    else:
        print("Claim fidelity: %d/%d = %.2f" % (claims["verified"], claims["made"], extra["fidelity"]))

    if blockers:
        print("Integrity blockers: " + ", ".join(blockers))

    if partial:
        print("Gate: none (a partial review does not decide a gate)")
        if args.require_pass:
            return 1
        return 0

    rule = "no blocker, total >= %s, every item >= %s%% of its points" % (
        fmt(thresholds["total"]), fmt(round(thresholds["item_share"] * 100, 2)))
    now = below(items, thresholds, "score")
    later = below(items, thresholds, "if_verified")
    if blockers:
        gate = "failed"
        reasons = ["integrity blocker " + ", ".join(blockers)]
    elif not now:
        gate = "passed"
        reasons = []
    elif not later:
        gate = "not decided"
        reasons = ["only unverified checks keep it from passing"] + now
        waiting = ["item %d (%d unverified)" % (item["n"], item["counts"]["unverified"])
                   for item in items if item["counts"]["unverified"]]
        reasons.append("waiting for: " + ", ".join(waiting))
    else:
        gate = "failed"
        reasons = now
        if later != now:
            reasons = reasons + ["even if the unverified checks pass: " + "; ".join(later)]
    print("Gate: %s (rule: %s)" % (gate, rule))
    for reason in reasons:
        print("  - " + reason)

    if args.require_pass and gate != "passed":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
