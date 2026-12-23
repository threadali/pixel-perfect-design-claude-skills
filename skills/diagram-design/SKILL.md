---
name: diagram-design
description: Design clear diagrams as Mermaid or SVG, including flowcharts, user flows, site maps, wireframes, architecture diagrams, sequence diagrams, data models, state diagrams, timelines and swimlanes. Picks the diagram type from the question being answered, limits each diagram to one idea, labels every arrow and writes a text summary. Use when asked to draw or create a diagram, flowchart, user flow, user journey, site map, wireframe, architecture diagram, system diagram, sequence diagram, ER diagram, process map, Mermaid diagram, or to make a README or document easier to follow with a visual.
metadata:
  version: 1.0.0
---

# Diagram design

A diagram is worth making when it answers a question faster than a paragraph would. Most bad diagrams try to show everything. This skill picks one question, the type that answers it, and keeps the picture small enough to read.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The question the diagram answers, written as a question.
2. Who reads it and what they already know.
3. Where it will live. A README, a document, a slide, a design file.
4. The facts to draw from. Code, a description, an existing page or product.

## The method
1. **Pick the type** from the table below. If two questions are being asked, draw two diagrams.
2. **List the boxes and the arrows in words first.** If there are more than about twelve boxes, split or group.
3. **Choose one direction.** Left to right for a process over time, top to bottom for a hierarchy.
4. **Label every arrow** with a verb or the thing that travels along it.
5. **Use Mermaid by default.** It lives as text beside the code and renders on GitHub. Use SVG when exact layout or brand style matters.
6. **Add colour only where it means something**, with a legend.
7. **Write a one or two sentence summary** under the diagram for people who cannot see it.
8. **Render it and look.** Fix crossings, clipped labels and anything unreadable at the size it will be shown.

## Which diagram for which question
| Question | Type | Mermaid keyword |
|---|---|---|
| What are the steps and decisions | Flowchart | `flowchart` |
| How does a person get from arriving to done | User flow | `flowchart` with screens as boxes |
| What pages exist and how are they nested | Site map | `flowchart TD` |
| What goes where on this screen | Wireframe | SVG or plain boxes, grey only |
| What are the parts and how do they connect | Architecture | `flowchart` with subgraphs |
| Who calls whom and in what order | Sequence | `sequenceDiagram` |
| What data exists and how it relates | Data model | `erDiagram` |
| What states can it be in and what moves it | State | `stateDiagram-v2` |
| Who does what, in which team or system | Swimlane | `flowchart` with one subgraph per lane |
| What happens when | Timeline | `timeline` or `gantt` |

## A small example
```mermaid
flowchart LR
  A[Visitor lands] --> B{Has an account?}
  B -- Yes --> C[Sign in]
  B -- No --> D[Sign up]
  C --> E[Dashboard]
  D --> E
```
Summary. A visitor signs in or signs up and both paths end on the dashboard.

## Rules that matter
- One diagram, one idea. A diagram that needs a long explanation is two diagrams.
- Name boxes the way the reader does, not by internal code names.
- The same shape always means the same kind of thing. Rectangles for steps, diamonds for decisions, cylinders for stores.
- Draw only what is true. For a system, read the code or ask. Never invent a service, a table or a step to make it look complete, and mark anything assumed.
- Wireframes stay grey with real text lengths. Colour and polish come later, through `design-direction`.
- A user flow shows the unhappy paths too. The error, the empty result, the way back.
- Avoid crossing lines. Reorder the boxes before adding bends.
- Keep text in the diagram short and at a size that survives a phone screen.
- Status colours keep their meaning. Red for a problem, never for a category.
- Show the diagram source so it can be edited later.

## Output format
1. The question and the type chosen, with the reason.
2. The diagram source, ready to paste.
3. The text summary.
4. Anything assumed or left out, and what a second diagram would cover.

## Related skills
`ux-audit` (map a flow before auditing it), `app-ui-design`, `landing-page-design`, `design-tokens` (colours for branded diagrams).

## Limits
Say whether the diagram was rendered and looked at or only written, which facts were supplied and which assumed, and that Mermaid rendering differs slightly between tools.
