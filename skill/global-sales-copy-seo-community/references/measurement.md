# Measurement and testing

## Metric hierarchy

Choose one primary business metric appropriate to the page:

- qualified lead or opportunity;
- completed purchase;
- revenue or contribution margin;
- activation, retention, or another verified business outcome.

Use supporting metrics only as diagnostics:

- search impressions, clicks, and CTR;
- engaged sessions or task completion;
- CTA clicks, form starts, and form completion;
- add-to-cart and checkout steps;
- comprehension, trust, and usability measures.

Ranking, traffic, CTR, conversion rate, revenue, and retention are not
interchangeable.

## Hypothesis

Use:

```text
Because [observed evidence], changing [one primary variable] for [declared audience]
is expected to improve [primary metric] while protecting [guardrails]. We will
consider the hypothesis unsupported if [falsification condition].
```

Avoid cosmetic synonym tests without a decision-relevant hypothesis.

## Test selection

- Use user-level A/B tests for page or journey variants when randomization,
  instrumentation, and traffic are adequate.
- Use SEO split tests across comparable pages when the intervention is applied at
  page-group level.
- Use moderated or unmoderated usability tests for comprehension and task failure.
- Use sequential release with baseline monitoring when randomization is impractical,
  while disclosing weaker causal confidence.

Do not describe an SEO page-group test as a user A/B test.

## Guardrails

Possible guardrails:

- qualified lead rate and lead quality;
- refund, cancellation, complaint, or unsubscribe rate;
- organic clicks and index coverage;
- page performance and accessibility;
- checkout or form error rate;
- margin, average order value, or sales-cycle quality.

## Decision rule

Define before launch:

- unit of randomization or comparison;
- primary metric and guardrails;
- minimum detectable effect or practical decision threshold;
- test window and stopping rule;
- data-quality checks and exclusions;
- owner of the final business decision.

Never declare a winner from a small, incomplete, or repeatedly inspected sample
without disclosing the limitation.
