---
name: accessibility-audit
description: Audit a website or app for accessibility against WCAG 2.2 level AA and return each failure with its success criterion, who it affects and the fix, covering keyboard use, visible focus, headings and landmarks, alt text, colour contrast, forms and errors, target size, zoom and reflow, motion and screen reader names. Use when asked for an accessibility audit, a WCAG audit or check, an a11y review, ADA or European Accessibility Act readiness, a screen reader or keyboard check, to make a site accessible, to fix accessibility issues, or to build a component that is accessible from the start.
metadata:
  version: 1.0.0
---

# Accessibility audit

Accessibility is whether people can use the thing. With a keyboard, with a screen reader, with large text, with tired eyes in sunlight. This skill checks the parts that fail most often, in the order that finds the worst problems first.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The pages or screens in scope and the main task on each.
2. The target. WCAG 2.2 level AA unless told otherwise.
3. What you can use. A live page, a browser, an automated checker, or only code.
4. Whether the person wants a report, fixes or both.

## The method
1. **Run an automated checker first** if you can. It finds about a third of problems. Never stop there.
2. **Do the keyboard run.** Tab through the main task from start to finish without a mouse.
3. **Check structure.** One `h1`, headings in order, landmarks, page title, language.
4. **Check names.** Every image, icon button, field and link has a name that makes sense read alone.
5. **Measure contrast** with the calculator in `color-palette`. Text, placeholders, field borders, icons, focus rings.
6. **Check forms and errors.**
7. **Resize.** Zoom to 200 percent, set the width to 320px, raise the text spacing.
8. **Check motion, media and timing.**
9. **Report each failure** with its criterion, who it blocks and the fix.

## What to check and the number behind it
| Check | Pass when | Criterion |
|---|---|---|
| Keyboard reach | Every action works with the keyboard and nothing traps focus | 2.1.1, 2.1.2 |
| Focus visible | The focused element always shows a clear indicator | 2.4.7 |
| Focus not hidden | Sticky bars and banners never cover the focused element | 2.4.11 |
| Skip link | The first Tab stop jumps to the main content | 2.4.1 |
| Text contrast | 4.5 to 1, or 3 to 1 for large text | 1.4.3 |
| Non text contrast | Field borders, icons and focus rings reach 3 to 1 | 1.4.11 |
| Colour alone | Nothing is signalled by colour only | 1.4.1 |
| Target size | Targets are at least 24 by 24 CSS px or well spaced | 2.5.8 |
| Images | Meaningful images have alt text and decorative ones have empty alt | 1.1.1 |
| Headings and labels | They describe the content. Fields have visible labels | 2.4.6, 3.3.2 |
| Names and roles | Custom controls expose a name, a role and a state | 4.1.2 |
| Errors | Named in text beside the field, with a suggestion | 3.3.1, 3.3.3 |
| Input purpose | Common fields carry `autocomplete` | 1.3.5 |
| Sign in | No memory test and no blocked paste | 3.3.8 |
| Zoom and reflow | Works at 200 percent and at 320px wide with no sideways scroll | 1.4.4, 1.4.10 |
| Motion | Anything moving for over five seconds can be paused | 2.2.2 |
| Dragging | Every drag has a single click or tap alternative | 2.5.7 |

## Rules that matter
- Use real HTML elements before ARIA. A `button` is better than a `div` with a role.
- Never remove the focus outline without a replacement that is at least as visible.
- Large text for contrast means 24px, or 18.66px in bold. Not 19px.
- 44px targets are the stronger level and the right size for touch. 24px is the AA floor. Do not fail a desktop button for being under 44px.
- Alt text says what the image is for, not what it looks like. A linked logo says where the link goes.
- Site navigation is a list of links and disclosure buttons, not a `menu` role.
- Announce changes that happen without a page load, once, through a status region.
- Report plain language first. "Screen reader users cannot tell what this button does", then the criterion number.
- An overlay widget does not make a site accessible. Fix the code.
- Passing this audit is not legal clearance. Say so.

## Output format
1. Summary. How many failures by severity and the three that block people most.
2. Findings table. Where, what fails, who it affects, criterion, fix, effort.
3. Contrast results from the calculator, unedited.
4. The keyboard run, step by step, with where it broke.
5. What was not tested. Real screen readers, real users, pages out of scope.

## Related skills
`color-palette` (the contrast calculator), `ui-states`, `typography`, `design-review`, `ux-audit`.

## Limits
Say which checks were done by tool, by hand or from code only, that no assistive technology users were involved, and that this is not a legal conformance statement.
