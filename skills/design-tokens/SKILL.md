---
name: design-tokens
description: Turn design decisions into a design system that code can follow, with design tokens for colour roles, spacing, type, radius, elevation and motion, written as CSS variables or a Tailwind theme, plus a short DESIGN.md that records the rules and the reasons. Use when asked to create a design system, set up design tokens, CSS variables for a theme, a Tailwind theme or config, a style guide, a DESIGN.md, consistent spacing or radius, a white label or client theme, or to clean up a codebase full of one off hex colours and pixel values.
metadata:
  version: 1.0.0
---

# Design tokens

A design stays consistent only when its decisions live in one place. Tokens are that place. Components read tokens, never raw values, so a change to one line changes the whole product.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The stack. Plain CSS, Tailwind, a component library, a native app.
2. What is decided already. Palette, typefaces, an existing theme file.
3. Whether a dark theme, a dense mode or client themes are needed.
4. Whether this is a new build or a clean up of existing code.

## The method
1. **Collect what exists.** In an existing codebase, list every hex value, font size, spacing value, radius and duration in use and count them. The count is the case for tokens.
2. **Write primitives.** The raw ramps. `grey-100` to `grey-900`, the accent ramp, the spacing steps.
3. **Write semantic tokens that point to primitives.** `text-muted` points to `grey-600`. Components use semantic tokens only.
4. **Cover every group** in the table below. Keep each group short.
5. **Name by job, not by look.** `surface-raised`, not `white-2`. `action-primary`, not `blue`.
6. **Name state tokens.** Hover, pressed, focus and disabled for each action role. Do not improvise a darker shade in each component.
7. **Write the theme file** for the stack, then a `DESIGN.md` beside it.
8. **Replace raw values** in components and add a lint rule that rejects new ones.

## The token groups
| Group | Starting set | Rule |
|---|---|---|
| Colour roles | Canvas, surface, raised, two borders, three text colours, accent, on accent, four status sets, focus ring | From `color-palette`, each pair measured |
| Spacing | 2, 4, 8, 12, 16, 24, 32, 48, 64 | A 4px base. Default trio is 8 tight, 16 normal, 32 between sections |
| Type | Four or five sizes, two weights, two line heights | From `typography` |
| Radius | 4, 8, 12 and full | An inner radius is the outer radius minus the padding between them |
| Elevation | Three or four levels | One system per product. Either borders or shadows, not both at random |
| Motion | 100, 150, 250 and 400 ms plus two easing curves | From `ui-motion` |
| Density | Compact, default, comfortable | Changes height and padding together. The font usually stays |

## What goes in DESIGN.md
- The character, world and signature from `design-direction`.
- Each token group with one line on when to use each value.
- The rules the team keeps breaking, each with its reason.
- What is deliberately not in the system, so nobody adds it back.
- Every correction a person gives during a build becomes a rule here with its reason. A correction given twice is a process failure.

## Rules that matter
- Components never hold a raw hex, px or ms value.
- A new token needs a reason. If two values nearly match, pick one.
- Dark theme is a second set of colour roles, not the light set inverted. See `dark-mode`.
- A client or white label theme swaps the colour role layer only. Spacing, type scale and radius stay.
- Not everything is a pill. Radius follows size.
- Spacing inside a group is smaller than spacing between groups.
- Tokens change nothing a person can see until they are approved. Show a before and after of two real screens first.

## Output format
1. The audit count, when cleaning up. How many distinct colours, sizes and gaps were found.
2. The token file for the stack, complete and ready to paste.
3. `DESIGN.md`.
4. The components that still hold raw values, as a list to work through.
5. What needs a person. Any value you had to guess.

## Related skills
`color-palette`, `typography`, `dark-mode`, `ui-motion`, `app-ui-design`, `design-review`.

## Limits
Say which values came from the person and which you proposed, that contrast was checked only where the calculator output is shown, and that nothing was applied to the codebase unless you were asked to.
