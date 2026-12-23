---
name: dashboard-design
description: Design a dashboard, KPI screen or report page that answers one question at a glance, with the dashboard type, layout, KPI tiles with comparisons, date ranges and filters, the right chart for each question, colour blind safe data colours and number formatting. Use when asked to design or build a dashboard, an analytics page, a KPI or metrics screen, an admin overview, a client report, a chart, which chart to use, chart colours, a colour blind safe palette, or when a dashboard is cluttered, full of pie charts or shows numbers with nothing to compare them to.
metadata:
  version: 1.0.0
---

# Dashboard design

A dashboard exists to answer a question fast. Most fail because they show every number available and compare none of them to anything. This skill picks the question, the few numbers that answer it and the right chart for each.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The one question this screen answers, written as a question.
2. Who looks at it, how often, and what they do next.
3. The metrics available, how fresh they are and what a good direction is for each.
4. The screen it is read on. A laptop, a wall monitor, a phone.

## The method
1. **Pick the type.** Monitoring live status needs alerts on top and few charts. Understanding trends needs a date range, a comparison and a way to drill down.
2. **Write the question as the subtitle** of the screen.
3. **Lay it out** most important top left, general to specific. Header with date range and filters, a KPI row, one main trend chart, then two to four supporting charts or small tables.
4. **Build each KPI tile** with the five parts below.
5. **Choose each chart from the table.**
6. **Set data colours** separately from status colours and check them.
7. **Design the loading, empty and stale data states.** Say when the data was last updated.
8. **Design the phone view as its own reduced screen.** KPIs first, one chart per width, then a table.

## A KPI tile has five parts
1. The metric name in plain words, with its definition on hover or focus.
2. The value, large, in tabular figures, shortened to three or four numerals such as 12.4K.
3. A comparison with a sign, an arrow and a colour. Never colour alone.
4. A small trend line for context.
5. The period and unit, visible or clearly inherited from the header.

Three to five tiles in the first row is a sensible house default. More means group or split.

## Chart choice
| Question | Use | Avoid |
|---|---|---|
| Compare categories | Bars, horizontal for long labels, sorted | Pie, radar |
| Change over time | Line, or columns for a few periods | Stacked areas with many series |
| Share of a whole | One stacked bar, or a pie with five parts or fewer | A donut with many slices |
| Spread of values | Histogram, box or dot plot | An average alone |
| Two measures related | Scatter | Two lines on two different axes |
| Are we on target | Bullet chart | Gauge or dial |
| Many series over time | Small multiples, or one line highlighted and the rest grey | Spaghetti lines |
| Exact values matter | A table | Any chart |

## Rules that matter
- Every number has a reference. Prior period, last year or a target, over like for like periods.
- Show the absolute change beside the percent when the base is tiny. Plus 300 percent from 2 to 8 misleads.
- Bars start at zero. Lines may not, but then the break must be obvious.
- No 3D, no dual axes, only light gridlines.
- Define the good direction per metric. Fewer errors is good, so a fall is green.
- Data colours and status colours are different sets. Red means a problem, never a category.
- Use at most seven distinct hues, then group or change the chart. The same category keeps the same colour everywhere.
- Vary lightness as well as hue so colour blind readers can tell series apart. Label lines directly where you can.
- Thin chart marks need 3 to 1 contrast against the background. Many popular palette colours fail on white as thin lines.
- Filters and the date range live in the URL so a shared link shows the same view.
- State the time zone and how fresh the data is.
- Give every chart a text summary or a table view for people who cannot read the picture.

## Output format
1. The question, the type and the audience.
2. The layout as a labelled sketch or a build.
3. Each tile and chart with its metric, comparison, chart type and reason.
4. The data colour set with contrast results.
5. What the data could not answer and what would be needed.

## Related skills
`app-ui-design`, `color-palette`, `ui-states`, `dark-mode`, `responsive-layout`, `accessibility-audit`.

## Limits
Say that metric definitions were taken as given, that no real data was checked for accuracy, and that the tile count and palette are defaults to adjust.
