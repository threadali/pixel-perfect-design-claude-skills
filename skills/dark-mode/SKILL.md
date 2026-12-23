---
name: dark-mode
description: Design and build a dark theme that is readable and does not look inverted, with its own surface, text, border and accent colours, elevation shown by lighter surfaces, every pair checked again for contrast, a theme switch that follows the system setting, and fixes for images, shadows and charts. Use when asked to add dark mode, a dark theme, a light and dark toggle or theme switcher, prefers color scheme support, or to fix a dark mode that looks washed out, glows, strains the eyes or has unreadable text.
metadata:
  version: 1.0.0
---

# Dark mode

A dark theme is a second palette, not the light one flipped. Inverting colours gives glowing accents, grey text nobody can read and shadows that vanish. This skill builds the dark palette role by role and checks it.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The light palette and its roles, from `color-palette` or the existing theme.
2. How colours are stored today. Tokens, a Tailwind theme, or raw values in components.
3. Where the product is used. A tool used all day needs a calmer dark theme than a marketing page.
4. Whether charts, photos, logos or code blocks appear.

## The method
1. **Confirm roles exist.** If components hold raw colours, run `design-tokens` first. Dark mode on raw values means editing every component twice.
2. **Build the dark surfaces.** Use the table below. Canvas is a dark grey, not pure black.
3. **Set the three text colours** as off whites. Pure white on a dark canvas vibrates.
4. **Retune the accent.** Lower the saturation and raise the lightness until it stops glowing, then check the label on it.
5. **Redo status colours.** Lighter text on a dark tint of the same hue.
6. **Measure every pair again** with the calculator in `color-palette`. A pair that passed in light tells you nothing about dark.
7. **Wire the switch.** Follow the system setting by default and remember a manual choice.
8. **Sweep the leftovers.** Images, shadows, borders, charts, focus rings, embedded content.

## Dark surfaces
| Role | Light theme habit | Dark theme rule |
|---|---|---|
| Canvas | White or near white | Dark grey tinted toward the brand hue, not `#000000` |
| Surface | Same as canvas or slightly darker | One step lighter than canvas |
| Raised and overlay | Shadow lifts it | A lighter surface lifts it. Shadows barely show on dark |
| Borders | Dark at low opacity | Light at low opacity, checked at 3 to 1 for field edges |
| Text main | Near black | Off white, around 87 to 93 percent lightness |
| Accent | Saturated | Less saturated and lighter |
| Focus ring | Dark or accent | Must show against both the control and the canvas |

## The switch
- Offer three choices in plain words. Light, Dark, Use system setting.
- Default to the system setting through `prefers-color-scheme`.
- Set `color-scheme` on the root so form controls and scrollbars match.
- Apply the saved choice before the first paint, or the page flashes the wrong theme on load.
- Store the choice per person, not per device, when the product has accounts.

## Rules that matter
- Every pair is measured in both themes. No exceptions for "it looks fine".
- Higher things are lighter. Keep the same order of elevation in both themes.
- Photos and illustrations made for a white page need a dark version, a border or a slightly dimmed treatment. Never invert a photo.
- A logo needs a version that works on dark. Ask for one rather than recolouring it.
- Chart colours picked for white often fail on dark. Check each mark at 3 to 1.
- Do not reduce everything to low contrast grey to look calm. Body text still needs 4.5 to 1.
- Test with the operating system high contrast setting turned on.
- A dark theme is optional. A product that only has time for one theme should do one well.

## Output format
1. The dark palette as a table. Role, light value, dark value.
2. Calculator output for every dark pair.
3. The switch code for the stack.
4. The sweep list. Each image, chart, shadow and embed with what it needs.
5. What you could not check, such as real devices and high contrast settings.

## Related skills
`color-palette`, `design-tokens`, `accessibility-audit`, `dashboard-design`, `design-review`.

## Limits
Say that colours were checked by calculation and not on real screens, that OLED and low brightness viewing were not tested, and which images still need a dark version from the owner.
