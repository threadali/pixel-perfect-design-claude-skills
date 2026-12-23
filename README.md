# Pixel Perfect · Claude Design Skills and Agents

Claude design skills for Claude Code that make your UI and UX look hand made instead of AI generated. You get 16 design skills and 6 agents for design direction, colour palettes, typography, design systems and design tokens, dark mode, landing pages, SaaS app UI, dashboards, mobile UI, design review, UX audits and WCAG accessibility audits. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 16](https://img.shields.io/badge/skills-16-brightgreen.svg)](#the-16-design-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-design-agent-team)

**Who it is for.** Founders, developers, vibe coders, freelancers and agencies who build websites and apps with Claude Code and are tired of the same purple gradient, three cards and a sparkle icon.

**What you get.**

- Three real design directions to choose from before a single screen is built
- A colour palette where every text and background pair is measured for WCAG contrast
- A type scale, design tokens and a DESIGN.md your code can follow
- Landing pages, app screens, dashboards and mobile screens with every state designed
- A design review that names what looks generated and ranks what to fix
- UX audits and accessibility audits with evidence, severity and a fix for each finding
- Two small calculators that run on plain Python, with nothing to install
- Nothing built, changed or published without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/pixel-perfect-design-claude-skills
/plugin install pixel-perfect-design@pixel-perfect-design
```

On Claude Code 2.1.275 or later one line does both steps.

```
/plugin install pixel-perfect-design --marketplace threadali/pixel-perfect-design-claude-skills
```

Then just ask. "Design a landing page for my bike repair shop", "Why does this page look AI generated" or "Check these colours for contrast". Claude picks the right design skill by itself.

Prefer plain files? Copy the skills and agents into your Claude folder instead.

```
git clone https://github.com/threadali/pixel-perfect-design-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r pixel-perfect-design-claude-skills/skills/* ~/.claude/skills/
cp pixel-perfect-design-claude-skills/agents/*.md ~/.claude/agents/
```

## The 16 design skills

The skills follow the order a good designer works in. Decide the look, write it down as a system, build the screens, then review them with fresh eyes.

```mermaid
flowchart LR
  A[Direction] --> B[System]
  B --> C[Screens]
  C --> D[Review]
  D --> C
```

### Design direction and design system skills

| Skill | Ask it to |
|---|---|
| `design-direction` | Offer three visual directions that fit your business and build only the one you pick |
| `color-palette` | Build an accessible colour palette and measure every pair for WCAG contrast |
| `typography` | Choose fonts and set a type scale with fluid heading sizes |
| `design-tokens` | Turn the decisions into design tokens, a Tailwind or CSS theme and a DESIGN.md |
| `dark-mode` | Build a dark theme that is readable and does not look inverted |
| `responsive-layout` | Fix spacing, hierarchy and breakpoints so a page works from phone to wide monitor |

### UI design skills for landing pages, apps, dashboards and mobile

| Skill | Ask it to |
|---|---|
| `landing-page-design` | Design a landing page or homepage that could not belong to any other business |
| `app-ui-design` | Design SaaS screens, admin panels, tables, forms and settings that feel solid |
| `dashboard-design` | Design a dashboard that answers one question, with the right chart for each number |
| `mobile-ui-design` | Design iOS and Android screens with the sizes and habits of each platform |
| `ui-states` | Design empty, loading and error states and stress test a UI with worst case data |
| `ui-motion` | Decide what should animate, how fast, and what should stay still |

### Design review, UX audit and accessibility audit skills

| Skill | Ask it to |
|---|---|
| `design-review` | Review a page from screenshots and rank what looks generic, broken or untrue |
| `ux-audit` | Run a heuristic evaluation with severity scores and a retest plan |
| `accessibility-audit` | Check WCAG 2.2 AA and report each failure with who it blocks and the fix |

### Diagram skill

| Skill | Ask it to |
|---|---|
| `diagram-design` | Draw flowcharts, user flows, wireframes and architecture diagrams as Mermaid or SVG |

## WCAG contrast checker and type scale calculator

Two small scripts ship inside the skills. They use the Python standard library only, so there is nothing to install. Claude runs them for you, or you can run them yourself.

```
$ python skills/color-palette/scripts/contrast.py "#9ca3af" "#ffffff" "#ffffff" "#2563eb" --suggest
#9ca3af on #ffffff   contrast 2.53 to 1
  Body text (needs 4.5)                        fail
  Large text, 24px or 18.66px bold (needs 3)   fail
  Icons, field borders, focus rings (needs 3)  fail
  Enhanced body text, AAA (needs 7)            fail
  Nearest shade that passes body text          #6d7787 (4.52 to 1)

#ffffff on #2563eb   contrast 5.16 to 1
  Body text (needs 4.5)                        pass
  Large text, 24px or 18.66px bold (needs 3)   pass
  Icons, field borders, focus rings (needs 3)  pass
  Enhanced body text, AAA (needs 7)            fail

1 of 2 pairs pass for body text.
```

```
$ python skills/typography/scripts/type_scale.py --base 17 --ratio 1.25 --steps 4
Body 17px, ratio 1.2 on phones and 1.25 on wide screens, fluid from 360px to 1280px

Step      Phone     Wide   CSS value
sm        14.2px   14.2px   0.885rem
base      17.0px   17.0px   1.062rem
lg        20.4px   21.2px   clamp(1.275rem, 1.254rem + 0.0924vw, 1.328rem)
xl        24.5px   26.6px   clamp(1.53rem, 1.479rem + 0.226vw, 1.66rem)
2xl       29.4px   33.2px   clamp(1.836rem, 1.742rem + 0.416vw, 2.075rem)
3xl       35.3px   41.5px   clamp(2.203rem, 2.05rem + 0.68vw, 2.594rem)
```

The second script also prints the same values as a block of CSS variables ready to paste.

## The design agent team

Talk to `design-director`. It plans the job and hands parts to the UX researcher, UI designer, design system keeper, accessibility reviewer and diagram designer, then checks their work against screenshots and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

## A worked example

One request to the `design-review` skill about a made up invoicing tool called Ledgerly. The owner described the page instead of sharing it. A centred hero on a purple to blue gradient, a pill badge that says New, the headline "Supercharge your workflow", three buttons, three cards with an emoji each, and body text in `#9ca3af` on white.

Three of the eight findings it returned, with only the punctuation tidied.

| # | Severity | Where | What happens | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | Broken | Body text | Grey text on white is too faint to read comfortably. | Measured 2.53 to 1. Body text needs 4.5. It fails even the large-text minimum of 3. | Use a dark grey such as `#4b5563` for body text. Keep `#9ca3af` for decoration only. |
| 2 | Weak | Headline | "Supercharge your workflow" never says invoicing. Any competitor's logo could sit above it. | It fails the five-second test. What is this, who is it for? | Say what it does and for whom, e.g. "Send invoices and get paid on time, for freelancers", using only claims that are true. |
| 3 | Weak | Hero buttons | Three buttons of similar weight leave no obvious next step. | Start free, Book a demo and Watch video compete. | Make Start free the one main button, Book a demo a quiet link, and Watch video a play link on the product picture. |

It ran the contrast calculator by itself and reported the measured ratio instead of an opinion. It said at the top that nothing was verified visually, listed what it could not check, and asked for the page or the gradient colours before going further. It also offered three directions to pick from before any rebuild. The full reply is in [docs/examples/landing-page-design-review.md](docs/examples/landing-page-design-review.md).

## How it behaves

Every skill restates your brief, works from your real material and marks anything it could not check as not checked instead of guessing. It looks at screenshots before it calls a screen done. It measures contrast instead of judging it by eye. It never invents a review, a logo, a photo or a number to make a mockup look finished. Suggestions stay suggestions until you confirm them.

## FAQ

### How do I make Claude Code design better UI?

Give it a method and make it decide the look before it writes code. Left alone, Claude builds the most common page it has seen. The `design-direction` skill makes it read your business first, offer three directions that differ in structure, and wait for your choice.

### Why does AI generated UI all look the same?

Because nobody chose anything. A purple gradient, a centred hero, three identical cards and an emoji are the defaults that appear when no decision was made. `design-review` lists those habits with where each one sits on your page and what to put in its place.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that tells Claude how to do one job. Claude reads the short description of each skill and loads the full method only when your request needs it. Install this set with the plugin commands above or copy the folders into `~/.claude/skills`.

### Can Claude check colour contrast for WCAG?

Yes, when it measures instead of guessing. The `color-palette` skill runs a contrast calculator on every pair, shows the ratio, and suggests the nearest shade that passes. Body text needs 4.5 to 1 and large text needs 3 to 1.

### Can Claude do an accessibility audit?

It can do the checks a careful reviewer does by hand and by tool. Keyboard reach, visible focus, headings, names, contrast, forms, zoom and motion. `accessibility-audit` reports each failure with its WCAG 2.2 criterion and says plainly what it could not test. It is not a legal conformance statement.

### Does it work with Tailwind, React and Next.js?

Yes. The skills decide the design and write it for your stack. Tokens come out as a Tailwind theme or as CSS variables, and screens are built in whatever framework your project uses.

### Does it work with Figma?

The skills work in code and from screenshots. If you export a frame or share a screenshot, `design-review` can compare your build with it and list every difference. There is no Figma plugin in this set.

### Does it work outside Claude Code?

The plugin install is for Claude Code. Each skill is a standard `SKILL.md` folder, so the same folders work anywhere Claude skills are supported. The agents need Claude Code.

### Will it redesign my site without asking?

No. It proposes directions and waits for your pick. A page with only a few problems gets those fixed and nothing else. A good page is left alone.

### Is it free?

Yes. The skills are MIT licensed. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | CRO and turning visitors into customers |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO from first audit to page one |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | AEO and getting named in AI answers |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and conversion tracking |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO and marketing agency, and we build sites and tools for clients every week. Claude writes the code fast, but the first draft of any screen looked like every other AI built page. These are the steps my team follows to get from that draft to something a client is proud of. Choose the look first, write it down, design the bad days as well as the good one, then look at the result before calling it done.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
