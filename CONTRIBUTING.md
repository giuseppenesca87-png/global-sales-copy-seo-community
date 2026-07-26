# Contributing

Contributions are welcome when they improve evidence quality, portability, safety,
or deterministic validation.

## Required invariants

Every change must preserve:

1. audit before implementation;
2. one adopted council recommendation, not separate lens reports;
3. explicit approval of target, action IDs, environment, and rollback before edits;
4. truth and applicable constraints above persuasion;
5. no guarantee of rankings, conversion, revenue, or market leadership;
6. no expert impersonation or false endorsement;
7. no private Pro corpus, named roster, source catalog, or specialist protocol.

## Before opening a pull request

- Explain the decision problem being solved.
- Add or update an evaluation case when behavior changes.
- Cite inspectable sources for factual or platform-dependent rules.
- Distinguish facts, reasonable inferences, and test hypotheses.
- Do not include client data, credentials, private correspondence, copied courses,
  books, paywalled material, or unpublished research.

Run:

```sh
python3 skill/global-sales-copy-seo-community/scripts/validate_skill.py
python3 skill/global-sales-copy-seo-community/scripts/run_evals.py
python3 -m py_compile \
  scripts/install.py \
  skill/global-sales-copy-seo-community/scripts/*.py
```
