#!/usr/bin/env python3
"""Type scale calculator with fluid CSS clamp values. Python standard library only.

Usage
  python type_scale.py [--base 16] [--ratio 1.25] [--mobile-ratio 1.2]
                       [--steps 5] [--min-width 360] [--max-width 1280]

base          body size in px
ratio         step ratio on wide screens
mobile-ratio  step ratio on phones, smaller so headings do not wrap badly
steps         how many sizes above body
min-width     the viewport where each size is at its smallest
max-width     the viewport where each size stops growing

Example
  python type_scale.py --base 17 --ratio 1.25 --steps 4
"""
import argparse
import sys

NAMES = ["sm", "base", "lg", "xl", "2xl", "3xl", "4xl", "5xl", "6xl", "7xl"]


def rem(px):
    return ("%.3f" % (px / 16.0)).rstrip("0").rstrip(".") + "rem"


def main():
    p = argparse.ArgumentParser(description="Type scale with fluid clamp values")
    p.add_argument("--base", type=float, default=16)
    p.add_argument("--ratio", type=float, default=1.25)
    p.add_argument("--mobile-ratio", type=float, default=1.2)
    p.add_argument("--steps", type=int, default=5)
    p.add_argument("--min-width", type=float, default=360)
    p.add_argument("--max-width", type=float, default=1280)
    a = p.parse_args()

    if not 12 <= a.base <= 24:
        p.error("base should be a body size between 12 and 24 px")
    if not 1.05 <= a.ratio <= 1.7 or not 1.05 <= a.mobile_ratio <= 1.7:
        p.error("ratios should sit between 1.05 and 1.7")
    if a.mobile_ratio > a.ratio:
        p.error("mobile-ratio should not be larger than ratio")
    if not 1 <= a.steps <= len(NAMES) - 2:
        p.error("steps should be between 1 and %d" % (len(NAMES) - 2))
    if a.max_width <= a.min_width:
        p.error("max-width must be larger than min-width")

    print("Body %gpx, ratio %g on phones and %g on wide screens, fluid from %gpx to %gpx"
          % (a.base, a.mobile_ratio, a.ratio, a.min_width, a.max_width))
    print()
    print("%-6s %8s %8s   %s" % ("Step", "Phone", "Wide", "CSS value"))
    css = []
    for n in range(-1, a.steps + 1):
        name = NAMES[n + 1]
        small = a.base * (a.mobile_ratio ** n)
        large = a.base * (a.ratio ** n)
        if n < 0:
            # Small text stays one size. Shrinking it further on wide screens hurts reading.
            large = small
        if abs(large - small) < 0.05:
            value = rem(large)
        else:
            slope = (large - small) / (a.max_width - a.min_width)
            intercept = small - slope * a.min_width
            value = "clamp(%s, %s + %.3gvw, %s)" % (rem(small), rem(intercept), slope * 100, rem(large))
        print("%-6s %7.1fpx %6.1fpx   %s" % (name, small, large, value))
        css.append("  --text-%s: %s;" % (name, value))
    print()
    print(":root {")
    print("\n".join(css))
    print("}")
    largest = a.base * (a.ratio ** a.steps)
    if largest > 96:
        print()
        print("Note. The largest size is %.0fpx. Above 96px a headline rarely fits a phone, so check it at 360px or drop a step." % largest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
