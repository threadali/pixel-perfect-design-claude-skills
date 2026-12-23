---
name: ui-states
description: Design and check every state of a component and a screen so nothing breaks with real data, covering hover, focus, pressed, disabled, loading, error and selected states, empty states, skeletons and spinners, form validation and error messages, and a stress test with worst case content such as long names, missing photos, zero items and huge counts. Use when asked to design an empty state, loading state, skeleton screen, error state or error message, form validation, a disabled button, button states, focus states, or to stress test or break a UI, check edge cases, or fix a layout that breaks with long text.
metadata:
  version: 1.0.0
---

# UI states

A mockup shows a screen on its best day. Real use is the other days. The list is empty, the name is forty characters long, the request fails. This skill designs those days on purpose and then tries to break the result.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The component or screen and what it shows.
2. Where its data comes from and how it can fail or be late.
3. Who can see it and who cannot.
4. Whether you are designing, building or only checking.

## The method
1. **List the component states** from the first table and design each one.
2. **List the screen states** from the second table and design each one.
3. **Write the words.** Every empty and error state gets a title, one line and one action.
4. **Feed it the worst realistic data** from the stress list and look at the result.
5. **Fix what broke.** Truncate, wrap, cap or redesign. Decide per case and say which.
6. **Report what you tried and what you could not try.**

## Component states
| State | Rule |
|---|---|
| Default | Looks pressable if it is, plain if it is not |
| Hover | A colour change. Never the only way to find an action |
| Focus | A visible ring, 2px outside the control, 3 to 1 contrast. Never removed without a replacement |
| Pressed | Responds within a tenth of a second |
| Selected | Shape as well as colour |
| Disabled | Says why nearby. For a form, prefer an enabled button that explains on click |
| Loading | Keeps its size, blocks a second click |
| Error | Icon, plain words and a border. Not colour alone |
| Read only | Looks different from disabled and can still be copied |

## Screen states
| State | What to show |
|---|---|
| Loading under 1 second | Nothing extra |
| Loading 1 to 10 seconds | A skeleton shaped like the content, with no jump when data lands |
| Loading over 10 seconds | Real progress, an estimate, a way to cancel or leave it running |
| Empty, first use | What this is for and one button to start |
| Empty, no results | What was searched and a way to clear the filters |
| Empty, all done | A plain confirmation, no fake celebration |
| Error | What happened, what to do next, a retry |
| No permission | Who can grant access and how to ask |
| Offline | The last data, marked as old |

## The stress list
- A very long unbroken value, such as an email address with no spaces.
- A one letter name and a missing name.
- A missing photo, and a photo with the wrong shape.
- Counts of zero, one and a huge number. "1 member", not "1 members".
- Text in a longer language. German runs about a third longer than English.
- A right to left language.
- A slow request, a failed request and a request that returns twice.
- The largest browser text size and 200 percent zoom.
- The narrowest screen with the longest content together.

## Forms and errors
- Labels sit above fields and stay visible. A placeholder is not a label.
- Mark fields as required or optional in words.
- Validate when the person leaves a field, or on submit. Never before they type.
- The message sits beside its field in the words of the label and says how to fix it. "Enter your first name", not "Invalid input".
- After a failed submit, show a summary at the top and move focus to it.
- Never clear what the person typed. Always allow paste.

## Rules that matter
- Never show "No records" while data is still loading.
- An error never lives only in a message that disappears by itself.
- Undo beats a confirmation dialog for anything reversible.
- Update the screen early only for safe, reversible actions. Never for payments or deletions.

## Output format
1. The state tables filled in for this component or screen.
2. The wording for each empty and error state.
3. Stress results as a table. Case, what happened, severity, fix.
4. Cases not tried and why.

## Related skills
`app-ui-design`, `mobile-ui-design`, `ui-motion`, `design-review`, `accessibility-audit`.

## Limits
Say which states were rendered and which were reasoned from code, that real network failures were simulated or not tested, and that translations were approximated by length.
