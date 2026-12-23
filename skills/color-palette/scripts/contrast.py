#!/usr/bin/env python3
"""WCAG 2.x contrast checker. Python standard library only.

Usage
  python contrast.py FG BG [FG BG ...] [--suggest]

Each pair is a text or icon colour followed by the background it sits on.
Colours are hex, with or without the hash, 3 or 6 digits.

Example
  python contrast.py "#6b7280" "#ffffff" "#9ca3af" "#ffffff" --suggest
"""
import colorsys
import math
import sys

CHECKS = [
    ("Body text (needs 4.5)", 4.5),
    ("Large text, 24px or 18.66px bold (needs 3)", 3.0),
    ("Icons, field borders, focus rings (needs 3)", 3.0),
    ("Enhanced body text, AAA (needs 7)", 7.0),
]


def fail(message):
    print("Error: " + message, file=sys.stderr)
    print("Usage: python contrast.py FG BG [FG BG ...] [--suggest]", file=sys.stderr)
    sys.exit(2)


def parse_hex(value):
    raw = value.strip().lstrip("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    if len(raw) != 6:
        fail("'%s' is not a 3 or 6 digit hex colour" % value)
    try:
        return tuple(int(raw[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        fail("'%s' is not a hex colour" % value)


def to_hex(rgb):
    return "#%02x%02x%02x" % rgb


def luminance(rgb):
    parts = []
    for channel in rgb:
        c = channel / 255.0
        parts.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def ratio(fg, bg):
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def shown(value):
    # Ratios never round up. 4.499 is a fail, so it is shown as 4.49.
    return "%.2f" % (math.floor(value * 100) / 100.0)


def suggest(fg, bg, target=4.5):
    """Move the foreground lighter or darker, keeping its hue, until it passes."""
    h, l, s = colorsys.rgb_to_hls(*(c / 255.0 for c in fg))
    best = None
    for direction in (-1, 1):
        for step in range(1, 201):
            new_l = l + direction * step / 200.0
            if new_l < 0 or new_l > 1:
                break
            rgb = tuple(int(round(c * 255)) for c in colorsys.hls_to_rgb(h, new_l, s))
            if ratio(rgb, bg) >= target:
                if best is None or step < best[0]:
                    best = (step, rgb)
                break
    return best[1] if best else None


def main(argv):
    want_suggest = "--suggest" in argv
    colours = [a for a in argv if a != "--suggest"]
    if any(a.startswith("--") for a in colours):
        fail("unknown option")
    if not colours or len(colours) % 2:
        fail("give colours in pairs, the foreground then its background")
    failures = 0
    for i in range(0, len(colours), 2):
        fg, bg = parse_hex(colours[i]), parse_hex(colours[i + 1])
        value = ratio(fg, bg)
        print("%s on %s   contrast %s to 1" % (to_hex(fg), to_hex(bg), shown(value)))
        for label, need in CHECKS:
            print("  %-44s %s" % (label, "pass" if value >= need else "fail"))
        if value < 4.5:
            failures += 1
            if want_suggest:
                fixed = suggest(fg, bg)
                if fixed:
                    print("  %-44s %s (%s to 1)" % ("Nearest shade that passes body text", to_hex(fixed), shown(ratio(fixed, bg))))
                else:
                    print("  No shade of this hue passes on this background. Change the background.")
        print()
    total = len(colours) // 2
    print("%d of %d pairs pass for body text." % (total - failures, total))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
