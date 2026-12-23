---
name: ui-motion
description: Decide where an interface should animate and where it should not, then specify each animation with its purpose, properties, duration and easing so it feels quick and never gets in the way, including hover and press feedback, menus, modals, page transitions, loading, scroll effects and reduced motion support. Use when asked to add animation, micro interactions, transitions, hover effects, a page transition, scroll animation, motion design for a website or app, to review animations, or to fix an interface that feels slow, janky, floaty or over animated.
metadata:
  version: 1.0.0
---

# UI motion

Good motion explains a change, confirms an action or keeps a place. Anything else is decoration that slows people down. This skill asks whether a thing should move at all before it says how.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The interface and the moments being considered for motion.
2. How often each moment is seen. Once, sometimes, or hundreds of times a day.
3. The stack. CSS, a JavaScript animation library, a native toolkit.
4. Whether you are adding motion, reviewing it or removing it.

## The method
1. **Ask how often it is seen.** The more often, the less it should move. Keyboard actions and things seen all day get no animation.
2. **Name the purpose.** Explain a change, confirm an action, keep a place, or show progress. If none fits, do not animate.
3. **Pick the duration** from the table below.
4. **Pick the easing.** Things entering slow down into place. Things leaving speed up. Nothing in a tool bounces.
5. **Animate only `transform` and `opacity`** where possible. Name the properties. Never `transition: all`.
6. **Make it interruptible.** A menu that is closing can be reopened mid way. Motion never blocks a click.
7. **Write the reduced motion version.** A short fade is a valid replacement.
8. **Watch it at normal speed and at a quarter speed**, then remove one animation.

## Durations
| Moment | Duration |
|---|---|
| Hover and press feedback | 80 to 160 ms |
| Tooltips and small popovers | 125 to 200 ms |
| Menus and dropdowns | 150 to 250 ms |
| Panels, drawers and modals | 200 to 300 ms |
| Page and view transitions | 300 to 400 ms |
| A rare first time moment | Up to 700 ms |

Leaving takes about three quarters of the time entering did.

## Where motion earns its place
- A pressed button responding at once.
- A panel sliding from the side it lives on, so people know where it went.
- A list item moving to its new position after a sort.
- A skeleton or progress bar during a real wait.
- One orchestrated entrance on a landing page. One, not a fade on every section.

## Where it does not
- Anything triggered from the keyboard many times a day.
- Numbers and data that people are trying to read.
- Cards that grow on hover.
- Pulsing or floating that marks nothing live.
- Everything flying in on load. Parallax.

## Rules that matter
- An interface should respond within a tenth of a second. Motion must never be the reason it does not.
- Scale popovers in from about 0.95, not from 0.
- Enter with a curve that slows down. Never ease in on an entrance.
- Honour `prefers-reduced-motion`. Remove movement and keep a fade.
- Nothing moves by itself for more than five seconds without a pause control.
- Nothing flashes more than three times a second.
- Animations must not shift the layout around them.
- Put durations and curves in tokens so the whole product moves the same way.
- Use `will-change` only after you have measured a problem.

## Output format
1. A table of every moment considered. Moment, how often seen, purpose, decision.
2. For each animation kept. Properties, duration, easing, reduced motion version.
3. The code for the stack.
4. Animations removed and why.
5. What you could not check, such as frame rate on a slow phone.

## Related skills
`design-tokens`, `ui-states`, `app-ui-design`, `landing-page-design`, `mobile-ui-design`, `design-review`.

## Limits
Say that timings are starting values to tune by eye, that performance was not measured on real devices unless stated, and which animations you saw running and which you read in code.
