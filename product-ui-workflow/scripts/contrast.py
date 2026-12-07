#!/usr/bin/env python3
"""WCAG 2.x contrast ratio of two colors, or of the color tokens in DESIGN.md.

Usage:
    python3 contrast.py "#111827" "#FFFFFF"
    python3 contrast.py "#6B7280" "#F7F8FA" --min 3
    python3 contrast.py --design DESIGN.md
    python3 contrast.py --design DESIGN.md text-secondary:surface danger:background:3
    python3 contrast.py --design DESIGN.md --colors colors-dark

Two colors: prints the ratio and whether it reaches 4.5:1 (text) and 3:1
(large text, user-interface components and meaningful graphics). The exit
status follows --min (default 4.5).

--design FILE: reads the "colors:" map from the YAML front matter of a
DESIGN.md file. Each pair is foreground:background, or
foreground:background:minimum; the minimum defaults to 4.5. A side of a pair
is a token name or a color such as #FFFFFF. --colors KEY reads another map of
the front matter instead, for a second theme (for example colors-dark).

--design FILE with no pairs checks the usual combinations:
    every text-* token on background and on every surface* token      4.5
    every on-X token on X                                             4.5
    primary, success, warning, danger, info on background and on
    every surface* token (as text or as a meaningful icon)            4.5
    border-strong on background and on every surface* token           3
    border on background                                              3, shown
                                                                      for information
border-strong is the token for the boundary of a control (an input, a
checkbox), which must reach 3:1 (WCAG 2.2 SC 1.4.11). border is the token for
lines that only separate or decorate, which need not; its ratio is shown and
does not change the exit status.

Colors are #RGB, #RRGGBB or #RRGGBBAA. An alpha value is ignored, with a
note, because the result then depends on what lies behind the color.

Exit status: 0 every required pair passes, 1 at least one fails, 2 the input
cannot be read.
"""

import argparse
import re
import sys

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
KEY_RE = re.compile(r"""^(?:"([^"]+)"|'([^']+)'|([^:#'"][^:]*?))\s*:(?:\s+(.*))?$""")
REF_RE = re.compile(r"^\{colors\.([^}]+)\}$")
STATUS_TOKENS = ("primary", "success", "warning", "danger", "info")
BORDER_TOKENS = ("border", "border-strong")


def fail(message):
    print("contrast.py: " + message, file=sys.stderr)
    sys.exit(2)


def read_front_matter(path):
    """Parse the YAML front matter of a file into nested dicts of strings.

    Handles what a token file needs: nested maps by indentation and
    "key: value" entries. Lists and multi-line values are skipped.
    """
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except (OSError, UnicodeDecodeError) as error:
        fail("cannot read %s: %s" % (path, error))
    start = next((i for i, line in enumerate(lines) if line.strip()), None)
    if start is None or lines[start].strip() != "---":
        fail("%s does not start with YAML front matter (a line holding only ---)" % path)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].strip() in ("---", "...")), None)
    if end is None:
        fail("%s: the front matter is not closed with ---" % path)

    root = {}
    stack = [(-1, root)]
    for line in lines[start + 1:end]:
        content = line.strip()
        if not content or content.startswith("#") or content.startswith("- "):
            continue
        match = KEY_RE.match(content)
        if not match:
            continue
        key = (match.group(1) or match.group(2) or match.group(3)).strip()
        value = (match.group(4) or "").strip()
        if value[:1] in ("'", '"'):
            closing = value.find(value[0], 1)
            value = value[1:closing] if closing > 0 else value[1:]
        elif not HEX_RE.match(value.split(" ")[0] if value else ""):
            value = re.sub(r"\s+#.*$", "", value)
        else:
            value = value.split(" ")[0]
        indent = len(line) - len(line.lstrip(" "))
        while stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if value == "":
            child = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = value
    return root


def parse_color(text):
    """Return ((r, g, b), had_alpha) for #RGB, #RGBA, #RRGGBB or #RRGGBBAA."""
    match = HEX_RE.match(text.strip())
    if not match:
        return None
    digits = match.group(1)
    if len(digits) in (3, 4):
        digits = "".join(ch * 2 for ch in digits)
    had_alpha = len(digits) == 8 and digits[6:].lower() != "ff"
    return tuple(int(digits[i:i + 2], 16) for i in (0, 2, 4)), had_alpha


def luminance(rgb):
    def channel(value):
        value = value / 255.0
        return value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4
    red, green, blue = (channel(v) for v in rgb)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def ratio(first, second):
    lighter, darker = sorted((luminance(first), luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def verdict(value, minimum):
    return "pass" if value >= minimum else "FAIL"


def load_colors(path, key="colors"):
    front = read_front_matter(path)
    colors = front.get(key)
    if not isinstance(colors, dict) or not colors:
        fail('%s: no "%s:" map in the front matter' % (path, key))
    resolved = {}
    for name, value in colors.items():
        if not isinstance(value, str):
            continue
        seen = set()
        while True:
            reference = REF_RE.match(value)
            if not reference or reference.group(1) in seen:
                break
            seen.add(reference.group(1))
            target = colors.get(reference.group(1))
            if not isinstance(target, str):
                break
            value = target
        resolved[name] = value
    return resolved


def side(text, colors, notes):
    """Resolve one side of a pair to (label, rgb)."""
    if text in colors:
        parsed = parse_color(colors[text])
        if parsed is None:
            fail("token %s has the value %r, which is not a #RGB, #RRGGBB or #RRGGBBAA color"
                 % (text, colors[text]))
        label = "%s %s" % (text, colors[text].upper())
    else:
        parsed = parse_color(text)
        if parsed is None:
            fail("%r is neither a color token in the file nor a #RGB, #RRGGBB or #RRGGBBAA color" % text)
        label = text.upper()
    if parsed[1]:
        notes.add("alpha ignored for %s; check it against the color it is drawn over" % label)
    return label, parsed[0]


def default_pairs(colors):
    pairs = []  # (fg, bg, minimum, required)
    surfaces = [name for name in colors if name.startswith("surface")]
    grounds = (["background"] if "background" in colors else []) + surfaces
    texts = [name for name in colors if name.startswith("text-")]
    for name in texts + [n for n in STATUS_TOKENS if n in colors]:
        for ground in grounds:
            pairs.append((name, ground, 4.5, True))
    for name in colors:
        if name.startswith("on-") and name[3:] in colors:
            pairs.append((name, name[3:], 4.5, True))
    if "border-strong" in colors:
        for ground in grounds:
            pairs.append(("border-strong", ground, 3.0, True))
    if "background" in colors and "border" in colors:
        pairs.append(("border", "background", 3.0, False))
    return pairs


def check_design(path, pair_args, key="colors"):
    colors = load_colors(path, key)
    notes = set()
    if pair_args:
        pairs = []
        for text in pair_args:
            parts = text.split(":")
            if len(parts) not in (2, 3) or not all(parts):
                fail("pair %r must be foreground:background or foreground:background:minimum" % text)
            minimum = 4.5
            if len(parts) == 3:
                try:
                    minimum = float(parts[2])
                except ValueError:
                    fail("the minimum in %r is not a number" % text)
                if not 1 <= minimum <= 21:
                    fail("the minimum in %r must lie between 1 and 21" % text)
            pairs.append((parts[0], parts[1], minimum, True))
    else:
        pairs = default_pairs(colors)
        if not pairs:
            fail("%s: nothing to check. Name the pairs, or define a background token and text-*, "
                 "on-* or status tokens" % path)

    rows = []
    failed = 0
    for foreground, background, minimum, required in pairs:
        fg_label, fg = side(foreground, colors, notes)
        bg_label, bg = side(background, colors, notes)
        value = ratio(fg, bg)
        if required:
            result = verdict(value, minimum)
            failed += result == "FAIL"
        else:
            result = "info: " + ("reaches" if value >= minimum else "below")
        rows.append(("%s on %s" % (fg_label, bg_label), "%.2f:1" % value, "min %g" % minimum, result))

    width = max(len(row[0]) for row in rows)
    for label, value, minimum, result in rows:
        print("%-*s  %8s  %-7s  %s" % (width, label, value, minimum, result))
    required_count = sum(1 for pair in pairs if pair[3])
    print("%d of %d required pairs pass." % (required_count - failed, required_count))
    if any(not pair[3] for pair in pairs):
        print("The border pair is shown for information: use border-strong, which is required at 3:1, "
              "for the boundary of a control.")
    for note in sorted(notes):
        print("Note: " + note)
    return 1 if failed else 0


def check_two(first, second, minimum):
    notes = set()
    fg_label, fg = side(first, {}, notes)
    bg_label, bg = side(second, {}, notes)
    value = ratio(fg, bg)
    print("%s on %s: %.2f:1" % (fg_label, bg_label, value))
    print("  4.5:1  text                                        %s" % verdict(value, 4.5))
    print("  3:1    large text, UI components, graphics         %s" % verdict(value, 3.0))
    if minimum not in (4.5, 3.0):
        print("  %g:1  (--min)                                     %s" % (minimum, verdict(value, minimum)))
    for note in sorted(notes):
        print("Note: " + note)
    return 0 if value >= minimum else 1


def main():
    parser = argparse.ArgumentParser(
        description="WCAG 2.x contrast ratio of two colors, or of the color tokens in DESIGN.md.")
    parser.add_argument("values", nargs="*",
                        help="two colors; or, with --design, pairs such as text-primary:surface or danger:background:3")
    parser.add_argument("--design", metavar="FILE", help="a DESIGN.md file with a colors: map in its front matter")
    parser.add_argument("--colors", metavar="KEY", default="colors",
                        help="with --design: the front-matter map to read (default colors; for example colors-dark)")
    parser.add_argument("--min", type=float, default=4.5, metavar="RATIO",
                        help="two-color mode: the ratio that decides the exit status (default 4.5)")
    args = parser.parse_args()

    if args.design:
        return check_design(args.design, args.values, args.colors)
    if len(args.values) != 2:
        fail('give two colors, for example: contrast.py "#111827" "#FFFFFF" (or use --design FILE)')
    if not 1 <= args.min <= 21:
        fail("--min must lie between 1 and 21")
    return check_two(args.values[0], args.values[1], args.min)


if __name__ == "__main__":
    sys.exit(main())
