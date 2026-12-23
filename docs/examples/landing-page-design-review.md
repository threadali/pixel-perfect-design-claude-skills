# Worked example. A design review of a landing page

This is one real reply from the `design-review` skill, run through the installed plugin in Claude Code. The business is made up. Ledgerly does not exist and no real page was reviewed. One closing line that came from the author's own local settings was removed. The punctuation was tidied. No finding, number or fix was changed.

## The request

> Review my SaaS landing page for a made up invoicing tool called Ledgerly. The hero is centred on a purple to blue gradient background, with a pill badge that says New, the headline 'Supercharge your workflow', three buttons (Start free, Book a demo, Watch video), and below it three cards that each have an emoji, a bold title and one vague line. Body text is #9ca3af on white. I cannot share screenshots right now.

## The reply

Contrast is now measured. Here is the review.

**Verdict.** The page reads as a template, not as an invoicing product, and the body text fails the readability standard. Almost every element you described is a default habit of AI-built pages, so this needs a new direction, not a patch.

Nothing was verified visually. Everything below comes from your description, and only the body text contrast was measured.

| # | Severity | Where | What happens | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | Broken | Body text | Grey text on white is too faint to read comfortably. | Measured 2.53 to 1. Body text needs 4.5. It fails even the large-text minimum of 3. | Use a dark grey such as `#4b5563` for body text. Keep `#9ca3af` for decoration only. |
| 2 | Weak | Headline | "Supercharge your workflow" never says invoicing. Any competitor's logo could sit above it. | It fails the five-second test. What is this, who is it for? | Say what it does and for whom, e.g. "Send invoices and get paid on time, for freelancers", using only claims that are true. |
| 3 | Weak | Hero buttons | Three buttons of similar weight leave no obvious next step. | Start free, Book a demo and Watch video compete. | Make Start free the one main button, Book a demo a quiet link, and Watch video a play link on the product picture. |
| 4 | Weak | Hero | A gradient sits where the product should be, so visitors cannot see what they would get. | You describe no product picture. | Show a real invoice screen beside the headline in a split layout. |
| 5 | Weak | Three cards | Emoji, bold title and a vague line tell the visitor nothing. Emoji also look different on every device. | Your own word for the lines is "vague". | Use fewer items with concrete facts (reminders, tax, payment links), each with a crop of the real screen, and one line-icon set or no icons. |
| 6 | Weak | Background | The purple to blue gradient is the most recognisable template signal, and an invoicing tool needs to look trustworthy. | Convention, not a hard failure. | Use one tinted neutral and one accent colour that means something. |
| 7 | Weak | "New" pill | The badge does not say what is new. | It is an unsourced claim. | Name the new thing and link to it, or remove the badge. |
| 8 | Fragile | Text on the gradient | The headline and buttons may be readable at one end of the gradient and not the other. | Not measured. I need the hex values. | Measure at the lightest point, or drop the gradient (row 6). |

**The one change that helps most.** Replace the headline and gradient with a plain statement of what Ledgerly does, next to a picture of the product. That fixes rows 2, 4 and 6 together.

**What I could not check.** Phone layout, spacing, button and focus states, fonts, forms, anything below the three cards, and contrast on the gradient. The suggested `#4b5563` is not yet measured either. It should land around 7.5 to 1. No real users were observed.

**Open questions**
1. Can you send the page file, a URL, or the gradient hex values? That lets me measure row 8 and check the phone layout.
2. Who is the buyer (freelancers, small agencies, finance teams), and is the one action Start free or Book a demo? This decides the headline and the main button.
3. Do you want the report only, or a rebuild? For a rebuild I would show three directions for you to pick from before building anything.
