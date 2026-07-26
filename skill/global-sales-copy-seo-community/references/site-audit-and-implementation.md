# Site audit and implementation

## Phase 1: read-only baseline

Record:

- exact target and access level;
- live URL, repository state, branch, and environment when available;
- page role, acquisition sources, and intended conversion;
- current copy, hierarchy, CTA, forms, proof, metadata, links, and tracking;
- visible defects, inaccessible surfaces, and unknowns;
- current analytics baseline supplied or directly observed;
- whether files, CMS, deployment, or analytics can be changed.

Set:

```yaml
implementation_authorized: false
```

Do not edit, commit, deploy, publish, change analytics, or send messages.

## Phase 2: evidence and council

Research the declared market as required. Build one case packet, convene relevant
lenses, and resolve conflicts. Do not ask the user to arbitrate between separate SEO,
copy, CRO, or UX reports.

## Phase 3: action plan

Each action must use:

```yaml
id: ACTION-01
priority: P0|P1|P2
target: "page, section, component, or configuration"
change: "exact proposed change"
rationale: "evidence or decision rule"
seo_effect: "expected effect or protected invariant"
conversion_effect: "expected effect or protected invariant"
effort: low|medium|high
readiness: ready_to_apply|needs_evidence|test_first
validation: "specific check"
rollback: "recovery method"
```

Expected effects are hypotheses unless directly measured.

## Phase 4: stop and request authorization

Return:

```yaml
implementation_authorized: false
proposed_action_ids: [ACTION-01]
required_approval:
  approved_action_ids: []
  exact_target: ""
  environment: ""
  rollback_path: ""
  deployment_authorized: false
  analytics_mutation_authorized: false
```

Do not treat “optimize it,” repository access, credentials, a prior implementation
on another target, or approval of the general strategy as authorization.

## Phase 5: validate authorization

Authorization is complete only when the user unambiguously approves:

- stable action IDs;
- exact target;
- local, staging, or production environment;
- backup, branch, version, or other rollback path;
- whether deployment is included;
- whether analytics mutations are included.

If any material field is missing, remain read-only and ask only for the missing
field.

## Phase 6: implement approved scope

Before edits:

- inspect actual files or CMS state;
- capture version-control status or a backup;
- preserve unrelated user changes;
- confirm that each change maps to an approved action ID.

During edits:

- apply only approved action IDs;
- preserve verified facts;
- preserve metadata, canonical, redirects, structured data, localization, consent,
  accessibility, analytics, and conversion paths unless an approved action requires
  a specific change;
- do not deploy or mutate analytics unless explicitly authorized.

## Phase 7: verify

In proportion to risk, verify:

- syntax, build, tests, and content rendering;
- desktop and mobile hierarchy;
- links, forms, CTA, checkout or lead path;
- title, headings, canonical, indexability, structured data, and `hreflang`;
- accessibility semantics and keyboard behavior;
- analytics and consent continuity;
- only approved action IDs changed.

Local success is not live deployment. Deployment success is not proof of conversion,
ranking, revenue, or correct analytics.

## Phase 8: report

Return:

- approved action IDs completed;
- exact files, pages, components, or settings changed;
- validation and observed result;
- diff or change record;
- unapproved, deferred, or blocked actions;
- remaining risks;
- rollback path;
- state: local, staging, deployed, or live-verified.
