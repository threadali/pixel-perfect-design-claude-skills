---
name: design-direction
description: Set the visual direction for a website or app before any screen is built, so the result looks chosen and not generated. Reads the business, writes its character, world and signature detail, then offers three directions that differ in structure with named colours, typefaces and a layout idea, and builds only the one the person picks. Use when asked to design a site or app, pick a look, make a design less generic, fix a design that looks AI generated or vibe coded, redesign a page, make a moodboard or style options, choose a visual identity, or whenever a frontend build starts with no design decided.
metadata:
  version: 1.0.0
---

# Design direction

A generic page comes from skipping one step. Nobody decided what this business should look like, so the defaults decided. This skill makes that decision first, shows real options, and lets a person choose before anything is built.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. What the business does and what it sells.
2. Who visits and what they came to do today.
3. The one action the page or product pushes.
4. What is true here that is not true of a competitor.

If a reference site is given, take its structure only. Section order, density and hierarchy can be borrowed. Artwork, wording and brand cannot.

## The method
1. **Write the character.** Two or three concrete words such as "calm, exact, a little warm". Clean, modern, sleek, minimal and premium are not answers because they fit every site.
2. **Name the world.** The place or material the trade belongs to. A bench and steel for a repair shop, paper and ink for a print studio, a ledger for an accountant. The world tints the neutrals and supplies the accent and the pictures.
3. **Pick one signature.** One small detail only this business would have, used the same way everywhere. One, not five.
4. **Keep real brand assets.** A logo file, a colour or a typeface somebody already chose stays, and the direction is built around it.
5. **Offer three directions.** Use the table below. They must differ in structure, not only in colour.
6. **Show each one** with the real headline on a phone width and a desktop width. A person chooses. Record the choice and the reason.
7. **Ask the swap question before building.** Would this design have come out the same for any similar business? If yes, change that part.
8. **Build one direction only**, then hand over to `design-tokens`.

## What each direction must state
| Part | What to write |
|---|---|
| Idea | One line that says what the design is trying to feel like and why it suits this business |
| Colours | Four to six named colours with hex values and the job of each |
| Type | One or two typefaces and what each is used for |
| Layout | One sentence on the header, the first screen and how offers are listed |
| Risk | The bold choice this direction makes and what could go wrong with it |

## Defaults to avoid unless the brief asks for them
- A violet to blue gradient on a band, card or button. Gradient text. Glowing shadows and blurred colour blobs.
- Cream background with a high contrast serif and a terracotta accent. Near black with one neon accent.
- Every block as the same rounded card with the same grey shadow. Three icon cards under the hero.
- A small capitals label above every heading. A pill badge above the headline. An arrow after every link.
- One word of the headline in another colour or in italics.
- A sparkle icon for anything automated. Emoji used as icons.
- The same body font on every project.

The person's own words win. If they ask for something on this list, say once what it costs and build it.

## Rules that matter
- Never build before a direction is chosen. A suggestion is not an approval.
- Spend boldness once. One or two places per page carry the colour and detail, and everything else stays quiet so those places read at once.
- A direction that only changes the colours is not a second direction.
- Never invent a logo, a review, a client name or a number to make a mockup look finished. Missing material stays a visible box that names what is needed.
- When a page already exists and has few generated habits, do not redesign it. Fix those habits with `design-review` and leave the rest alone.

## Output format
1. The four line restatement.
2. Character, world and signature.
3. Three directions in the table shape above.
4. Your recommended direction with the reason, clearly marked as a suggestion.
5. What you need from the person. The choice, any brand assets, any photos.

## Related skills
`color-palette`, `typography`, `design-tokens`, `landing-page-design`, `app-ui-design`, `design-review`.

## Limits
Say that taste is a judgement, that the directions were not tested with real visitors, and which brand assets you were given and which you assumed.
