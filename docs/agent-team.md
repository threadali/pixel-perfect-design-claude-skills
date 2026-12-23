# The design agent team

Six Claude Code agents that work like a small design studio. You talk to the design director. It plans the work, hands each part to the right specialist, checks what comes back against screenshots and gives you one result. Nothing is built before you choose a direction, and nothing is published or changed outside your project.

| Agent | Role | Skills it uses |
|---|---|---|
| `design-director` | Lead. Plans, briefs, checks and reports | All of them, through the specialists |
| `ux-researcher` | Finds where people get stuck and proves it | `ux-audit`, `design-review`, `ui-states`, `diagram-design` |
| `ui-designer` | Designs and builds the screens | `design-direction`, `landing-page-design`, `app-ui-design`, `dashboard-design`, `mobile-ui-design`, `responsive-layout`, `ui-states`, `ui-motion`, `design-review` |
| `design-system-keeper` | Owns colours, type, tokens and the dark theme | `color-palette`, `typography`, `design-tokens`, `dark-mode`, `ui-motion` |
| `accessibility-reviewer` | Checks WCAG 2.2 AA and measures contrast | `accessibility-audit`, `color-palette`, `ui-states`, `typography` |
| `diagram-designer` | Draws flows, wireframes and system diagrams | `diagram-design`, `design-tokens`, `ux-audit` |

```mermaid
flowchart TD
  You[You] --> D[design-director]
  D --> R[ux-researcher]
  D --> U[ui-designer]
  D --> S[design-system-keeper]
  D --> A[accessibility-reviewer]
  D --> G[diagram-designer]
  U -- asks for tokens --> S
  U -- sends screens --> A
  R -- sends findings --> U
```

Summary. You brief the design director, who hands work to five specialists. The UI designer takes tokens from the design system keeper and sends finished screens to the accessibility reviewer.

## How to start

Ask Claude Code for the lead by name.

```
Use the design-director agent to redesign our pricing page. The brief is in docs/brief.md.
```

You can also call a specialist directly when the job is narrow, for example the `accessibility-reviewer` for a WCAG check on one page.

## What the team will not do

- Build a look you have not chosen.
- Invent reviews, logos, photos or numbers to fill a mockup.
- Report a screen as done without looking at it.
- Publish, deploy or change anything outside your project.
