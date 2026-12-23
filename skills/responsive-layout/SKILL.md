---
name: responsive-layout
description: Lay out a page or screen so it works from a small phone to a wide monitor, with a spacing rhythm, a grid, visual hierarchy, breakpoints, fluid sizing, touch targets and a plan for tables, navigation and images on small screens. Use when asked about responsive design, mobile layout, a page that breaks on mobile, horizontal scroll on phones, breakpoints, CSS grid or flexbox layout, spacing and alignment, white space, visual hierarchy, a cluttered or cramped page, container queries, or making a desktop design work on a phone.
metadata:
  version: 1.0.0
---

# Responsive layout

Layout is where a design feels calm or crowded. Most layout problems are spacing problems, and most mobile problems come from designing wide first and squeezing later. This skill sets the rhythm, then proves it at four widths.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The page or screen and its one main action.
2. The content it must hold, with real lengths. The longest headline, the longest table, the number of nav items.
3. The devices that matter most, from analytics if available.
4. The stack. Plain CSS, Tailwind, a component library.

## The method
1. **Rank the content.** Write what the visitor must see first, second and third. The layout follows the ranking.
2. **Start at the narrowest width.** Design for 320 to 390px in one column, then add columns as space allows.
3. **Set the spacing rhythm** from the table below and use only those steps.
4. **Group by distance.** Things that belong together sit closer than things that do not. Space does the work that lines and boxes usually do.
5. **Choose breakpoints by content**, where the layout starts to look wrong, on one scale for the whole product.
6. **Decide the hard cases** now. Navigation, tables, long forms, images, anything fixed to the screen edge.
7. **Take screenshots at 320, 390, 768 and 1440px**, look at them, and fix what you see.

## Spacing rhythm
| Where | Phone | Wide screen |
|---|---|---|
| Inside a control | 8 to 12px | 8 to 12px |
| Between related items | 8 to 16px | 12 to 16px |
| Between groups | 24 to 32px | 32 to 48px |
| Between page sections | 64 to 80px | 96 to 128px |
| Page side margin | 16 to 20px | 24px and up, with a maximum content width |

All values sit on a 4px grid. Two sections on the same background share one gap, not two paddings added together.

## Hard cases on small screens
| Thing | What to do |
|---|---|
| Navigation | Show the links when there are four or fewer. Otherwise a menu button with a visible label |
| Data tables | Turn rows into labelled cards, or freeze the first column and scroll the rest. Comparison must stay possible |
| Long forms | One column, labels above fields, one question group per screen when it is long |
| Images | Give every image a width and height so the page does not jump while loading |
| Sticky bars | Keep them short and make sure they never cover the focused field or the main button |
| Hover actions | Anything shown on hover must also be reachable by tap and by keyboard focus |

## Rules that matter
- The squint test. With your eyes half closed, the purpose of the page and its main action are still the strongest shapes.
- No more than three text sizes and one main action in a single view.
- The same kind of thing gets the same size and gap everywhere.
- Touch targets are 44px on touch screens with 8px between them. The legal floor is 24 by 24px.
- Never disable zoom. Content must reflow at 320px without horizontal scrolling.
- Use `dvh` or `svh` for full height sections on phones, not `100vh`.
- Use container queries for components that live in different column widths.
- Structure carries information. A line, a number or a label must tell the reader something or it goes.
- Plan for missing material. A photo grid without photos needs a different layout, not empty boxes.
- On a wide monitor, stop growing. Cap the content width and let the margin grow.

## Output format
1. The content ranking.
2. The layout at each width, described or built, with the breakpoints chosen and why.
3. The spacing steps used.
4. The decision for each hard case that applies.
5. Screenshots at the four widths, or a clear statement that nothing was rendered.

## Related skills
`typography`, `design-tokens`, `landing-page-design`, `app-ui-design`, `mobile-ui-design`, `design-review`.

## Limits
Say which widths were actually rendered and which were reasoned from code, that real devices were not tested, and that content lengths were taken from what was supplied.
