# Synthetic read-only audit example

This example is synthetic. It demonstrates the output contract and does not claim
that a real website, market, conversion rate, or SERP was analyzed.

## Request

> Audit a fictional project-management SaaS landing page for US English buyers.
> Improve conversion without weakening organic intent. Do not modify anything.

## Decision gate

```yaml
status: REWRITE
publication_scope: supplied_asset
publishable: false
human_review_required: false
missing_inputs:
  - verified customer research
  - product analytics baseline
compliance_flags: []
```

## Council verdict

The page attempts to serve both first-time category education and high-intent product
evaluation, but its opening does neither decisively. The adopted direction is to
retain the commercial product-page role, state the best-fit user and operational
outcome clearly, move verified proof beside the relevant claims, and answer
evaluation questions below the first decision point. This protects organic task
completeness without placing generic SEO copy above the offer.

## Prioritized action plan

| ID | Priority | Target | Exact change | Rationale | SEO effect | Conversion effect | Effort | Readiness | Validation | Rollback |
|---|---|---|---|---|---|---|---|---|---|---|
| ACTION-01 | P0 | Hero | Replace the generic category claim with a verified audience, job, and outcome statement. | The current opening does not identify who the product is for or why it is different. | Preserve the primary category term naturally in the title, H1, or opening. | Hypothesis: faster message comprehension and stronger qualified CTA intent. | Low | needs_evidence | Five-second comprehension test plus verified product facts. | Restore the prior copy from version control. |
| ACTION-02 | P0 | Proof block | Move verified product and customer evidence directly under the claim it supports. | Unsupported claims create trust and compliance risk. | Improves factual clarity without adding keyword filler. | Hypothesis: lower anxiety among qualified evaluators. | Medium | needs_evidence | Claim ledger and proof-owner approval. | Revert the proof-block commit. |
| ACTION-03 | P1 | Evaluation content | Add concise sections for workflow, integrations, migration, security, and best-fit use cases. | High-intent buyers and organic visitors need decision-relevant completeness. | Expands relevant task coverage while preserving the commercial role. | Hypothesis: fewer unresolved objections before the CTA. | Medium | test_first | Search query review, usability test, and qualified-lead guardrail. | Remove the tested section or revert the experiment branch. |

## Integrated SEO safeguards

- Keep one commercial product-page intent.
- Do not add a word-count target or keyword-density requirement.
- Align title, H1, opening, proof, and CTA.
- Preserve canonical, structured data, internal links, and indexability unless an
  approved action explicitly changes them.

## Measurement plan

- Primary metric: qualified demo requests.
- Guardrails: demo quality, organic clicks, form error rate, and page accessibility.
- Hypothesis: clearer audience and proof alignment increases qualified demo requests
  without reducing organic clicks.
- Falsification condition: CTA activity rises while qualified demo rate or lead
  quality declines.

## Implementation authorization

```yaml
implementation_authorized: false
proposed_action_ids: [ACTION-01, ACTION-02, ACTION-03]
required_approval:
  approved_action_ids: []
  exact_target: ""
  environment: ""
  rollback_path: ""
  deployment_authorized: false
  analytics_mutation_authorized: false
```

No files, websites, analytics, or external systems were changed.
