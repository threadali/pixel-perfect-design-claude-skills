---
name: color-palette
description: Build a colour palette that is accessible and looks deliberate, with a tinted neutral ramp, three text colours, one accent, status colours and every text and background pair checked against WCAG contrast by a bundled calculator. Use when asked for a colour palette, colour scheme, brand colours for a website or app, which colours go together, a contrast check, a contrast ratio, whether text is readable on a background, WCAG colour contrast, accessible colours, or when a design uses too many colours or washed out grey text. Always run the calculator instead of judging contrast by eye.
metadata:
  version: 1.0.0
---

# Colour palette

Most palettes fail in the same two ways. Too many colours fight for attention, and grey text is too pale to read. This skill builds a small palette where every colour has a job and every pair is measured.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. Any colour that is already fixed. A logo colour, a brand guide, an existing site.
2. The character and world from `design-direction`, if one was chosen.
3. Where it runs. Marketing site, logged in app, dashboard, phone app.
4. Whether a dark theme is needed.

## The method
1. **Start from what is fixed.** Keep a real brand colour. If nothing is fixed, take the accent from the world the business belongs to.
2. **Build one neutral ramp.** Nine to eleven steps from near white to near black, tinted slightly toward the accent hue. Pure grey next to a coloured accent looks dead.
3. **Assign roles** from the table below. A role is a job, not a shade.
4. **Choose one accent.** It marks the main action and little else. If everything is the accent, nothing is.
5. **Add status colours** only where they mean something. Green for good, red for bad, amber for warning, blue for information. Each needs a text shade, a tint for backgrounds and an icon, because colour alone is not enough.
6. **Measure every pair** with the calculator. Text on each surface it can sit on, the button label on the accent, placeholder text, borders of fields, icons and the focus ring.
7. **Fix the failures** with the suggested shade and measure again.
8. **Hand the roles to `design-tokens`.**

## Roles every palette needs
| Role | Job | Contrast needed |
|---|---|---|
| Canvas | Page background | none |
| Surface | Cards, panels, fields | none |
| Border subtle | Dividers that only decorate | none |
| Border input | Edges of fields and controls | 3 to 1 against the surface |
| Text main | Body and headings | 4.5 to 1 |
| Text secondary | Supporting text | 4.5 to 1 |
| Text muted | Hints and placeholders | 4.5 to 1 |
| Accent | Main action | 3 to 1 against the page as a shape |
| On accent | Label on the accent | 4.5 to 1 |
| Focus ring | Keyboard focus | 3 to 1 against what is next to it |
| Status | Success, warning, danger, info | Text 4.5 to 1 on its own tint |

Large text means 24px and up, or 18.66px and up in bold. It needs 3 to 1.

## The contrast calculator
The script is in this skill at `scripts/contrast.py`. It uses the Python standard library only.

```
python scripts/contrast.py "#6b7280" "#ffffff" "#9ca3af" "#ffffff" --suggest
```

Give colours in pairs, the foreground then its background. `--suggest` prints the nearest shade of the same hue that passes for body text. The exit code is 1 when any pair fails, so it can guard a build.

## Rules that matter
- Never judge contrast by eye or from a screenshot. Run the calculator and paste its output.
- Ratios do not round up. 4.49 to 1 is a fail.
- Check the main button on every background it can sit on, including coloured bands.
- Use solid colours for text, not black at half opacity. The result changes with whatever is underneath.
- A gradient may shift tone inside one colour. It should not run from one hue to another.
- Never use colour as the only signal. Pair it with an icon, a word or a shape.
- Disabled controls and logos are exempt from the contrast rules, so do not fail them.
- Colour blind readers are common, about 1 man in 12. Vary lightness between colours, not only hue.

## Output format
1. The palette as a table. Role, name, hex, where it is used.
2. The calculator output for every pair, unedited.
3. Failures and the fix chosen for each.
4. The pairs you could not check and why.

## Related skills
`design-direction`, `design-tokens`, `dark-mode`, `accessibility-audit`, `dashboard-design` (data colours for charts).

## Limits
Say that contrast was measured for flat colours only, that text on photos and gradients needs a check at its worst point, and that brand colours were kept as given.
