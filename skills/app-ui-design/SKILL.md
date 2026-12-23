---
name: app-ui-design
description: Design the interface of a logged in product such as a SaaS web app, CRM, admin panel or client portal, covering the app shell and sidebar, data tables, forms and save behaviour, settings, search and filters, onboarding, billing, roles and AI assistant features, with sizes and patterns that suit dense tools. Use when asked to design or build a SaaS UI, app UI, admin panel, CRM screen, settings page, data table, sidebar navigation, command palette, onboarding flow, billing page or chat assistant UI, or when an app looks cheap, cluttered or AI made.
metadata:
  version: 1.0.0
---

# App UI design

A logged in product is used for hours, not seconds. What matters is that people find things, trust what they see and never lose work. This skill sets the shell, the patterns and the sizes that make a tool feel solid.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. What the product does and the three tasks people do most.
2. Who uses it and how often. All day operators need density, occasional users need guidance.
3. Mouse and keyboard, touch, or both.
4. What exists already. Tokens, a component library, screens to match.

## The method
1. **Draw in greys first.** Hierarchy must work without colour.
2. **Set the shell.** Left sidebar with icons and labels, two levels at most, settings last. Top bar with workspace, search, notifications and account.
3. **Give every view a URL.** Filters, tabs and date ranges live in the address so a link reproduces the screen.
4. **Design the three main tasks end to end** before any secondary screen.
5. **Pick each pattern from the table below.**
6. **Build every state** with `ui-states`. Loading, empty, error, no results, no permission.
7. **Run the main task with the keyboard only.**
8. **Open each screen at the smallest and a large window and read the screenshots.** Passing tests does not prove a screen is good.

## Patterns
| Need | Pattern |
|---|---|
| Several steps to finish one job | A wizard, one screen per step, steps listed and the current one marked |
| Many settings | Headed groups with a visible boundary, label and value on one row, a short hint per option |
| A list of records | A table with sort, filters shown as chips, a count, bulk actions, row actions inside the row |
| Saving a form | One save model per form. Either a Save button or autosave, never both mixed |
| A destructive action | Undo where possible. Otherwise a confirm that names the consequence |
| Values the system can work out | Fill them in as editable rows with a note of where each came from. The person confirms |
| A choice the AI could make several ways | Show the options with a preview each. The person picks, then it generates |
| A control that cannot act right now | Disable it and say why next to it |
| Anything longer than a second | Show progress |

## Sizes for dense tools
- Body text 14px. Controls 32 to 36px high with a mouse, 44px on touch.
- Table rows 40px by default. Offer compact and comfortable presets and remember the choice.
- Numbers right aligned in tables with tabular figures. Text left aligned.
- Icons 16px in dense areas, 20px by default, one set and one stroke weight. Icons carry labels unless they are universal.

## Rules that matter
- One primary action per view gets the accent colour.
- Button labels say the outcome. "Create workspace" and "Delete file", never "Submit" or "Yes".
- Plain labels. No internal names, standards codes or jargon on screen.
- A suggestion is never applied until the person confirms it.
- Errors never live only in a message that disappears. Keep what the person typed.
- Money actions get a review screen and a clear pending then completed state. Never pretend they succeeded early.
- Cancelling a subscription must be as easy to find as signing up.
- AI features say they are AI, can be stopped while they write, show real sources beside each claim, and ask before they change data or send anything.
- The product still works when the AI feature is off.
- Right to left languages need logical CSS properties and mirrored layout, but never mirrored numbers, logos or media controls.

## Output format
1. The restatement and the three main tasks.
2. The shell and the navigation map.
3. Each screen with its pattern, states and sizes, built or specified.
4. The keyboard run. What worked and what did not.
5. Open decisions, each with your recommended default.

## Related skills
`design-tokens`, `ui-states`, `dashboard-design`, `ui-motion`, `dark-mode`, `ux-audit`, `accessibility-audit`.

## Limits
Say that the sizes are sound defaults and not laws, which screens were rendered and looked at, and that nothing was tested with real users.
