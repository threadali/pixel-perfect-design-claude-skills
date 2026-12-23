---
name: ux-audit
description: Run a UX audit of a website or app as a heuristic evaluation, checking the key screens against the ten usability heuristics and a checklist for clarity, navigation, forms, visual design, accessibility, mobile and honesty, with every finding scored for severity from 0 to 4, backed by evidence and ranked for fixing. Use when asked for a UX audit, UX review, usability audit, heuristic evaluation, usability review, why users are confused or drop off, whether a product is easy to use, a full site or app audit, or a usability test plan. For a visual critique of one page use design-review.
metadata:
  version: 1.0.0
---

# UX audit

A UX audit finds where people get stuck, with evidence, and says which problems to fix first. It is wider than a visual review. It follows real tasks across the key screens and scores what it finds on a known scale.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The product or site and the people who use it.
2. The three to five tasks that matter most, written as goals without naming any button.
3. The screens you can see. Live pages, screenshots, a staging link, or only code.
4. Any data on hand. Analytics, recordings, support tickets, reviews.

## The method
1. **Pick three to six key templates.** For a site, home, a category or service page, a detail page, a form or checkout, contact. For an app, a list, a detail, settings, billing.
2. **Walk each task** as a first time user would and note every hesitation.
3. **Check each template against the ten heuristics** and the eight areas below.
4. **Log every finding** with its template, area, the heuristic or standard it breaks, evidence, severity, fix and effort.
5. **Score severity** on the 0 to 4 scale, judging how often it happens, how much it hurts and whether people can get past it.
6. **Rank** by severity, then by traffic, then by how close the screen is to the money. Say that this ranking is a house rule.
7. **Report** the top five first, then the full table, then the retest plan.

If you cannot see the product, still produce the table with the areas you will check for each named screen and mark every row "to verify".

## The ten heuristics
| # | Heuristic | Ask |
|---|---|---|
| 1 | Visibility of system status | Does it always show what is happening? |
| 2 | Match with the real world | Does it use the user's words, not internal ones? |
| 3 | User control and freedom | Is there an undo and a clear way out? |
| 4 | Consistency and standards | Does the same thing look and behave the same everywhere? |
| 5 | Error prevention | Does the design stop the mistake before it happens? |
| 6 | Recognition over recall | Must people remember anything from another screen? |
| 7 | Flexibility and efficiency | Are there faster paths for frequent users? |
| 8 | Minimal design | Is anything on screen competing with what matters? |
| 9 | Help with errors | Do errors say what went wrong and how to fix it, in plain words? |
| 10 | Help and documentation | Is help easy to find at the point of need? |

## The eight areas
A clarity and first impression. B navigation and structure. C the heuristics. D forms and conversion. E visual design. F accessibility. G mobile. H honesty and compliance, such as hidden costs, hard cancellation and undisclosed AI.

## The severity scale
0 not a usability problem. 1 cosmetic, fix if time allows. 2 minor, low priority. 3 major, high priority. 4 usability catastrophe, must fix before release.

## Rules that matter
- "Feels cluttered" is not a finding. Every row names a heuristic, a standard or a law and shows evidence.
- One reviewer misses many problems. Three to five independent reviewers find most. If you are the only one, say so.
- Watch what people do, not what they say. Analytics and recordings outrank opinions, yours included.
- Never quote a rule with a number it does not contain. No law of UX says "seven items".
- List honesty and compliance issues apart, for legal review. You are not giving legal advice.
- A usability test needs about five people per kind of user per round. Fix, then test five more.
- Findings are suggestions until the person accepts them. Change nothing yourself.

## Output format
1. Summary with the top five issues and the single most damaging one.
2. Findings table. Template, area, issue, heuristic or standard, evidence, severity, fix, effort.
3. Honesty and compliance flags, listed apart.
4. Retest plan. Which tasks, how many people, what counts as fixed.
5. What you could not see or check.

## Related skills
`design-review`, `accessibility-audit`, `ui-states`, `app-ui-design`, `diagram-design` (to map the user flow).

## Limits
Say how many reviewers took part, which screens were seen live and which from screenshots or code, that no real users were observed unless they were, and that severity is a judgement.
