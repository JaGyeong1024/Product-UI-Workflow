#!/usr/bin/env python3
"""Find raw visual values (colors and px sizes) in UI source code.

Usage:
    python3 raw_values.py src
    python3 raw_values.py src --design DESIGN.md
    python3 raw_values.py src --design DESIGN.md --tokens-file src/theme.ts --strict

Without --design it lists every raw value by how often it occurs, with one
place where it occurs. Use this to see which values an existing UI really
uses before writing them down as tokens.

With --design FILE it reads the tokens from the YAML front matter of a
DESIGN.md file and reports every raw value in the source that is not one of
them, with file and line. Tokens read: every color under "colors", and every
px value under "spacing", "rounded", "typography" (fontSize, lineHeight) and
"components". A size is compared with the tokens of its own kind: a padding,
margin, gap or offset with "spacing"; a font size or line height with
"typography"; a radius with "rounded"; any other size (width, height, border,
shadow) with all of them. The values 0 and 1px are always allowed.

What is collected:
    colors   #RGB, #RGBA, #RRGGBB, #RRGGBBAA, rgb(), rgba(), hsl(), hsla()
    sizes    px values in a style context: a CSS declaration, a style
             property in script or markup (padding, margin, gap, fontSize,
             width, height, borderRadius and the like), or an arbitrary
             value in a utility class such as p-[13px] or text-[#333]

What is not collected: unitless numbers in style objects (padding: 12),
rem, em and % values, named colors, and breakpoints in @media, @container
and @supports lines. A color-like word in script, such as the anchor
"#fade", can be reported by mistake; read the line before acting on it.

Files scanned: .css .scss .less .ts .tsx .js .jsx .vue .svelte .html.
Skipped: node_modules, dist, build, .next, .git, coverage and *.min.* files.

A file that defines the tokens in code (CSS custom properties, a theme
object, a utility-class configuration) is compared like any other, so a value
in it that DESIGN.md does not have is reported. To skip such a file, name it
with --tokens-file, which can be repeated.

Exit status: 0 done, 1 with --strict when a value outside the tokens was
found, 2 the input cannot be read.
"""

import argparse
import colorsys
import os
import re
import sys

EXTENSIONS = {".css", ".scss", ".less", ".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte", ".html"}
CSS_EXTENSIONS = {".css", ".scss", ".less"}
MARKUP_EXTENSIONS = {".vue", ".svelte", ".html"}
SKIP_DIRS = {"node_modules", "dist", "build", ".next", ".git", "coverage"}

HEX_TOKEN_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
KEY_RE = re.compile(r"""^(?:"([^"]+)"|'([^']+)'|([^:#'"][^:]*?))\s*:(?:\s+(.*))?$""")
HEX_RE = re.compile(r"(?<![\w&#.])#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
FUNC_RE = re.compile(r"\b(rgba?|hsla?)\(([^()]*)\)", re.IGNORECASE)
PX_RE = re.compile(r"(?<![\w.#])(\d+(?:\.\d+)?|\.\d+)px\b")
NUMBER_RE = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)%?")
UTILITY_RE = re.compile(r"(?<![\w-])-?[a-z][\w:/.-]*-\[([^\]\s]+)\]")
CUSTOM_PROPERTY_RE = re.compile(r"^\s*--[\w-]+\s*:")
PROPERTY_BEFORE_RE = re.compile(r"([A-Za-z][A-Za-z-]*)[\"']?\s*:\s*[^;:{}]*$")
LINK_BEFORE_RE = re.compile(r"(?:href|to|src|id|for|url)\s*[=(]\s*[\"']?$", re.IGNORECASE)
AT_RULE_RE = re.compile(r"^\s*@(media|container|supports|custom-media)\b", re.IGNORECASE)
STYLE_OPEN_RE = re.compile(r"<style\b", re.IGNORECASE)
STYLE_CLOSE_RE = re.compile(r"</style\s*>", re.IGNORECASE)

STYLE_PREFIXES = ("padding", "margin", "border", "outline", "inset", "gap", "scrollmargin", "scrollpadding")
STYLE_PROPERTIES = {
    "rowgap", "columngap", "gridgap", "fontsize", "lineheight", "letterspacing", "wordspacing",
    "width", "height", "minwidth", "maxwidth", "minheight", "maxheight", "blocksize", "inlinesize",
    "top", "right", "bottom", "left", "flexbasis", "boxshadow", "textshadow", "textindent",
    "gridtemplatecolumns", "gridtemplaterows", "gridautocolumns", "gridautorows", "translate",
    "transform", "strokewidth", "size", "font", "flex", "background", "backgroundsize",
    "backgroundposition", "filter", "backdropfilter",
}


def fail(message):
    print("raw_values.py: " + message, file=sys.stderr)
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
        elif not HEX_TOKEN_RE.match(value.split(" ")[0] if value else ""):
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


def normalize_hex(digits):
    digits = digits.lower()
    if len(digits) in (3, 4):
        digits = "".join(ch * 2 for ch in digits)
    if len(digits) == 8 and digits[6:] == "ff":
        digits = digits[:6]
    return "#" + digits


def function_to_hex(name, inner):
    """Convert the inside of rgb()/rgba()/hsl()/hsla() to a hex color, or None."""
    cleaned = re.sub(r"deg\b", "", inner, flags=re.IGNORECASE)
    if re.search(r"[A-Za-z$@{]", cleaned):
        return None
    parts = NUMBER_RE.findall(cleaned)
    if len(parts) not in (3, 4):
        return None
    try:
        if name.lower().startswith("rgb"):
            channels = []
            for part in parts[:3]:
                value = float(part[:-1]) * 2.55 if part.endswith("%") else float(part)
                channels.append(max(0, min(255, int(round(value)))))
        else:
            hue = (float(parts[0].rstrip("%")) % 360) / 360.0
            saturation = max(0.0, min(1.0, float(parts[1].rstrip("%")) / 100.0))
            lightness = max(0.0, min(1.0, float(parts[2].rstrip("%")) / 100.0))
            red, green, blue = colorsys.hls_to_rgb(hue, lightness, saturation)
            channels = [int(round(c * 255)) for c in (red, green, blue)]
        digits = "".join("%02x" % c for c in channels)
        if len(parts) == 4:
            part = parts[3]
            alpha = float(part[:-1]) / 100.0 if part.endswith("%") else float(part)
            alpha = max(0.0, min(1.0, alpha))
            if alpha < 1.0:
                digits += "%02x" % int(round(alpha * 255))
        return "#" + digits
    except (ValueError, OverflowError):
        return None


def px_key(text):
    value = float(text)
    return ("%g" % value) + "px", value


SPACING_NAME_RE = re.compile(r"^(padding|margin|gap|rowgap|columngap|inset|top|right|bottom|left)")
SPACING_UTILITY_RE = re.compile(r"^-?(p[xytrbl]?|m[xytrbl]?|gap(-[xy])?|space-[xy]|inset(-[xy])?|top|right|bottom|left)$")
CSS_NAME_RE = re.compile(r"([A-Za-z-]+)\s*:[^:;{]*$")
UTILITY_NAME_RE = re.compile(r"([A-Za-z-]+)-\[$")


def size_group(name, utility=False):
    """spacing, type, radius or other, from a property or utility-class name."""
    if not name:
        return "other"
    name = name.lower()
    if utility:
        name = name.split(":")[-1]
        if SPACING_UTILITY_RE.match(name):
            return "spacing"
        if name in ("text", "leading"):
            return "type"
        if name.startswith("rounded"):
            return "radius"
        return "other"
    if name.startswith("--"):
        return "other"
    name = name.replace("-", "")
    if "radius" in name:
        return "radius"
    if name in ("fontsize", "lineheight"):
        return "type"
    if SPACING_NAME_RE.match(name):
        return "spacing"
    return "other"


def is_style_property(name):
    name = name.replace("-", "").lower()
    return name in STYLE_PROPERTIES or name.startswith(STYLE_PREFIXES)


def design_tokens(path):
    front = read_front_matter(path)
    colors = set()
    sizes = {"spacing": set(), "type": set(), "radius": set(), "other": set()}

    def collect_px(node, group, only=None):
        if isinstance(node, dict):
            for key, value in node.items():
                if isinstance(value, dict):
                    collect_px(value, group, only)
                elif only is None or key in only:
                    collect_px(value, group)
        elif isinstance(node, str):
            for match in PX_RE.finditer(node):
                sizes[group].add(px_key(match.group(1))[1])
                sizes["other"].add(px_key(match.group(1))[1])

    for value in (front.get("colors") or {}).values() if isinstance(front.get("colors"), dict) else []:
        if isinstance(value, str):
            match = HEX_TOKEN_RE.match(value.strip())
            if match:
                colors.add(normalize_hex(match.group(1)))
                continue
            function = FUNC_RE.search(value)
            if function:
                converted = function_to_hex(function.group(1), function.group(2))
                if converted:
                    colors.add(converted)
    collect_px(front.get("spacing"), "spacing")
    collect_px(front.get("rounded"), "radius")
    collect_px(front.get("typography"), "type", only={"fontSize", "lineHeight"})
    collect_px(front.get("components"), "other")
    if not colors and not sizes["other"]:
        fail('%s: no color or px tokens found under "colors", "spacing", "rounded", "typography" '
             'or "components" in the front matter' % path)
    return colors, sizes


def scan_file(path):
    """Return a list of findings: (line number, kind, key, shown, on custom property line)."""
    extension = os.path.splitext(path)[1].lower()
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = handle.read().splitlines()
    except OSError:
        return None
    findings = []
    in_comment = False
    in_style = extension in CSS_EXTENSIONS
    in_value = False
    for number, raw in enumerate(lines, start=1):
        line = raw
        if in_comment:
            end = line.find("*/")
            if end < 0:
                continue
            line = " " * (end + 2) + line[end + 2:]
            in_comment = False
        line = re.sub(r"/\*.*?\*/", lambda m: " " * len(m.group(0)), line)
        start = line.find("/*")
        if start >= 0:
            line = line[:start]
            in_comment = True
        line = re.sub(r"<!--.*?-->", lambda m: " " * len(m.group(0)), line)
        stripped = line.strip()

        css_line = in_style
        if extension in MARKUP_EXTENSIONS:
            if STYLE_OPEN_RE.search(line):
                in_style = True
                css_line = True
            if STYLE_CLOSE_RE.search(line):
                in_style = False
        if not stripped or stripped.startswith("//"):
            continue

        selector_line = False
        if css_line and not in_value:
            selector_line = stripped.endswith("{") or (
                stripped.endswith(",") and ";" not in stripped and "(" not in stripped
                and ":" not in stripped.split("#")[0])
        at_rule = bool(AT_RULE_RE.match(line))
        custom = bool(CUSTOM_PROPERTY_RE.match(line))
        utility_spans = [match.span(1) for match in UTILITY_RE.finditer(line)]

        # In a one-line rule such as "#fab { color: #111 }", what precedes the
        # opening brace is the selector.
        selector_end = line.find("{") if (css_line and not in_value) else -1

        if not selector_line:
            for match in HEX_RE.finditer(line):
                if match.start() < selector_end:
                    continue
                if not css_line and LINK_BEFORE_RE.search(line[:match.start()]):
                    continue
                key = normalize_hex(match.group(1))
                findings.append((number, "color", key, key, custom))
            for match in FUNC_RE.finditer(line):
                key = function_to_hex(match.group(1), match.group(2))
                if key is None:
                    continue
                shown = re.sub(r"\s+", " ", match.group(0).lower())
                findings.append((number, "color", key, "%s (%s)" % (shown, key), custom))

        if not at_rule and not selector_line:
            for match in PX_RE.finditer(line):
                if match.start() < selector_end:
                    continue
                before = line[:match.start()]
                in_utility = any(lo <= match.start() < hi for lo, hi in utility_spans)
                group = "other"
                if in_utility:
                    in_context = True
                    low = max(lo for lo, hi in utility_spans if lo <= match.start() < hi)
                    prefix = UTILITY_NAME_RE.search(line[:low])
                    group = size_group(prefix.group(1) if prefix else "", utility=True)
                elif css_line:
                    tail = before[max(selector_end, 0):]
                    in_context = in_value or ":" in tail
                    name = CSS_NAME_RE.search(tail)
                    if name and not custom:
                        group = size_group(name.group(1))
                else:
                    name = PROPERTY_BEFORE_RE.search(before)
                    in_context = bool(name and is_style_property(name.group(1)))
                    if name:
                        group = size_group(name.group(1))
                if not in_context:
                    continue
                key, value = px_key(match.group(1))
                findings.append((number, "size:" + group, value, key, custom))

        if css_line:
            if stripped.endswith((";", "{", "}")):
                in_value = False
            elif ":" in stripped and not selector_line:
                in_value = True
    return findings


def source_files(root):
    for directory, names, files in os.walk(root):
        names[:] = sorted(name for name in names if name not in SKIP_DIRS)
        for name in sorted(files):
            if ".min." in name:
                continue
            if os.path.splitext(name)[1].lower() in EXTENSIONS:
                yield os.path.join(directory, name)


def main():
    parser = argparse.ArgumentParser(description="Find raw visual values (colors and px sizes) in UI source code.")
    parser.add_argument("source", help="the directory that holds the UI source")
    parser.add_argument("--design", metavar="FILE", help="a DESIGN.md file whose front matter holds the tokens")
    parser.add_argument("--tokens-file", metavar="PATH", action="append", default=[],
                        help="a file that defines the tokens in code and is to be skipped (repeatable)")
    parser.add_argument("--strict", action="store_true",
                        help="with --design: exit with status 1 when a value outside the tokens is found")
    args = parser.parse_args()

    if not os.path.isdir(args.source):
        fail("%s is not a directory" % args.source)
    if args.strict and not args.design:
        fail("--strict needs --design")
    for path in args.tokens_file:
        if not os.path.isfile(path):
            fail("--tokens-file %s is not a file" % path)
    named_token_files = {os.path.realpath(path) for path in args.tokens_file}

    colors, sizes = design_tokens(args.design) if args.design else (set(), {})

    scanned = 0
    unreadable = []
    skipped = []
    occurrences = []  # (path, line, kind, key, shown)
    for path in source_files(args.source):
        shown_path = os.path.relpath(path)
        if os.path.realpath(path) in named_token_files:
            skipped.append(shown_path)
            continue
        findings = scan_file(path)
        if findings is None:
            unreadable.append(shown_path)
            continue
        scanned += 1
        for number, kind, key, shown, _ in findings:
            occurrences.append((shown_path, number, kind, key, shown))

    if scanned == 0 and not skipped:
        fail("no UI source files (%s) found under %s" % (" ".join(sorted(EXTENSIONS)), args.source))

    print("Scanned %d file%s under %s." % (scanned, "" if scanned == 1 else "s", args.source))
    if skipped:
        print("Token files skipped: " + ", ".join(skipped))
    if unreadable:
        print("Could not read: " + ", ".join(unreadable))

    if not args.design:
        for kind, title in (("color", "Colors"), ("size", "Sizes")):
            groups = {}
            for path, number, found_kind, key, shown in occurrences:
                if found_kind.split(":")[0] != kind:
                    continue
                entry = groups.setdefault(key, [0, shown, "%s:%d" % (path, number)])
                entry[0] += 1
            total = sum(entry[0] for entry in groups.values())
            print("%s: %d distinct, %d use%s" % (title, len(groups), total, "" if total == 1 else "s"))
            ordered = sorted(groups.items(), key=lambda item: (-item[1][0], str(item[0])))
            width = max([len(entry[1]) for _, entry in ordered] + [1])
            for _, (count, shown, place) in ordered:
                print("  %4d  %-*s  %s" % (count, width, shown, place))
        return 0

    outside = []
    matched = 0
    for path, number, kind, key, shown in occurrences:
        if kind == "color":
            allowed = key in colors
        else:
            allowed = key in sizes[kind.split(":")[1]] or key in (0.0, 1.0)
        if allowed:
            matched += 1
        else:
            where = {"size:spacing": " (not in spacing)", "size:type": " (not in typography)",
                     "size:radius": " (not in rounded)"}.get(kind, "")
            outside.append((path, number, shown + where))
    print("Tokens read from %s: %d color%s, %d size%s."
          % (args.design, len(colors), "" if len(colors) == 1 else "s",
             len(sizes["other"]), "" if len(sizes["other"]) == 1 else "s"))
    print("Values that match a token (or are 0 or 1px): %d" % matched)
    distinct = len({shown for _, _, shown in outside})
    print("Values outside the tokens: %d (%d distinct)" % (len(outside), distinct))
    width = max([len("%s:%d" % (path, number)) for path, number, _ in outside] + [1])
    for path, number, shown in sorted(outside):
        print("  %-*s  %s" % (width, "%s:%d" % (path, number), shown))
    return 1 if (args.strict and outside) else 0


if __name__ == "__main__":
    sys.exit(main())
