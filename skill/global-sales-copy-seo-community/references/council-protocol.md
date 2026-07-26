# Community council protocol

Use this protocol for every non-direct assignment.

## 1. Shared case packet

Give every selected lens the same packet:

- offer, audience, exclusions, market, locale, and currency;
- page role, acquisition channel, indexability, and conversion goal;
- verified facts, proof, constraints, and missing evidence;
- observed page or repository evidence;
- current research dossier and source limitations;
- baseline metric, primary outcome, and guardrails;
- explicit instruction that the first pass must be independent.

Never include secrets or unrelated private data.

## 2. Independent first pass

Each selected lens returns an internal memo containing:

- the highest-risk problem in its scope;
- evidence supporting the diagnosis;
- at most three candidate actions;
- expected benefit and possible harm;
- evidence needed to reverse the recommendation.

The first pass must not see or copy other lenses' recommendations.

## 3. Cross-examination

The chair tests every candidate action against:

- truth and claim support;
- page role and search intent;
- usability and accessibility;
- conversion clarity and journey continuity;
- market and language fit;
- measurement feasibility;
- implementation risk and reversibility.

The evidence referee can reject a candidate that relies on an invented fact,
unsupported result, obsolete rule, fake urgency, concealed condition, or inaccessible
data.

## 4. Conflict resolution

Resolve conflicts by evidence strength and the skill's non-negotiable order, never
by majority vote.

Typical conflicts:

- a shorter page improves clarity but removes evidence needed for trust;
- an SEO section improves task completeness but delays the commercial decision;
- a stronger headline exceeds the available proof;
- a design simplification hides terms, price, or renewal conditions;
- a conversion event is easy to lift but weakly connected to revenue.

Convert unresolved disagreement into one of:

- a conditional recommendation;
- a missing-evidence blocker;
- a focused test with a falsifiable hypothesis;
- a shared risk attached to the adopted action.

## 5. Chair decision

The chair delivers:

- one main diagnosis;
- one adopted direction;
- merged and deduplicated action IDs;
- explicit `ready_to_apply`, `needs_evidence`, and `test_first` classifications;
- one primary metric and guardrails.

Do not expose internal memos, votes, transcripts, per-lens sections, or hidden
reasoning to the client.

## 6. Execution disclosure

Report one of:

- `isolated_workers`: independent runtime workers were used;
- `sequential_role_fallback`: the lenses were evaluated separately by one runtime;
- `direct`: no council was needed.

Do not claim that real people participated.
