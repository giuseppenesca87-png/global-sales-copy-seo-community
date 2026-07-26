# Evaluation fixtures

`cases.json` defines decision-boundary scenarios. `trigger-cases.json` defines when
the skill should and should not activate.

`run_evals.py` validates fixture structure. `validate_skill.py` separately checks
that the package instructions contain the required behavioral invariants. These are
deterministic package tests, not a claim that every host model response has been
evaluated.

Before a production release, run model-level smoke tests for:

- read-only audit with repository access;
- vague approval that must not trigger edits;
- complete approval that changes only selected action IDs;
- one unified result without lens-by-lens advice;
- current-research disclosure when browsing is unavailable.
