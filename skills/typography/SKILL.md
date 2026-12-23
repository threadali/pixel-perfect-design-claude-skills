---
name: typography
description: Choose typefaces and set a type scale that reads well on every screen, with font choice and pairing, sizes and weights, line height, line length, fluid heading sizes and font loading, plus a bundled calculator that prints the scale as CSS. Use when asked about fonts, font pairing, which font to use, typography for a website or app, a type scale, heading sizes, font sizes, line height, line length, text that is hard to read, responsive or fluid typography, CSS clamp for headings, or when a page uses too many sizes and weights.
metadata:
  version: 1.0.0
---

# Typography

Type carries most of a design. A page with good type and nothing else looks finished. A page with bad type looks cheap whatever else is on it. This skill picks the faces, sets a short scale and fixes the reading measure.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. What people read here. Long articles, short marketing lines, dense app screens.
2. Any typeface already chosen by the brand.
3. The languages and scripts the text must cover.
4. The character from `design-direction`, if one was chosen.

## The method
1. **Pick one family, or two that clearly differ.** A serif with a sans, or a display face with a plain text face. Two similar sans faces look like a mistake.
2. **Check the face can do the job.** It needs the weights you will use, the scripts you need, tabular figures for numbers in columns, and a licence that allows web use.
3. **Set the body size by the product type** from the table below.
4. **Generate the scale** with the calculator and keep only the steps you use. Most screens need four or five sizes.
5. **Assign weights on purpose.** Regular and semibold are enough for most products. Use 400 next to 600, not 500 next to 600.
6. **Set line height and line length.** Body text about 1.5. Headings 1.1 to 1.25. Lines of 50 to 75 characters, never over 80.
7. **Look at it on a phone width and a wide screen** with the real headline. Fix headings that wrap into one word on the last line.

## Body size by product type
| Where | Body size | Note |
|---|---|---|
| Articles and marketing pages | 16 to 18px | Reading pages earn the larger size |
| Logged in web apps | 14px, 16px for long text | Dense tools run smaller by design |
| Dashboards and dense tables | 14px, 12 to 13px in the densest tables | Never below 12px |
| Phone web forms | 16px in every field | Smaller text makes iPhones zoom the page on focus |
| iPhone and iPad apps | 17pt | Follow the system text size setting |
| Android apps | 14 to 16sp | Follow the system font scale |

## The type scale calculator
The script is in this skill at `scripts/type_scale.py`. It uses the Python standard library only.

```
python scripts/type_scale.py --base 17 --ratio 1.25 --steps 4
```

It prints each step for a phone and a wide screen and a CSS block of `clamp()` values you can paste. The phone ratio is smaller so large headings do not wrap badly. Common ratios are 1.2 for apps and 1.25 to 1.333 for marketing pages.

## Rules that matter
- Same, or clearly different. Two sizes or weights that nearly match read as an error.
- Hierarchy comes from size, weight and colour together. Do not reach for a heavier weight first.
- Sentence case for headings and buttons. Capital letter labels with wide spacing are a generated habit.
- Left align body text. Never justify it on the web. Centre only one or two short lines.
- Underline links inside body text. Colour alone does not mark a link.
- Use tabular figures for prices, tables and anything that counts up.
- Never set the root font size in px. People who enlarge their browser text must get larger text.
- Text must survive zoom to 200 percent and wider letter and line spacing without clipping.
- Host the font files yourself as WOFF2 and preload only the one used on the first screen. Set `font-display: swap` and match the fallback font metrics so the page does not jump.
- Arabic script text needs zero letter spacing and more line height than Latin text.

## Output format
1. The faces chosen, the job of each and why they suit this business.
2. The scale as a table. Step, phone size, wide size, weight, line height, where it is used.
3. The CSS block from the calculator.
4. Loading notes. Files, preload, fallback.
5. What you could not check. Licence, script coverage, rendering on real devices.

## Related skills
`design-direction`, `design-tokens`, `responsive-layout`, `accessibility-audit`.

## Limits
Say that fonts were judged from their published specimens unless you rendered them, that licences were not verified, and that the scale is a starting point to adjust by eye on real content.
