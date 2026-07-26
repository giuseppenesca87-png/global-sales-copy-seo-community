#!/usr/bin/env python3
"""Validate the Community decision and trigger fixtures."""

from __future__ import annotations

import json
import sys
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
ALLOWED_STATUSES = {"PASS", "REWRITE", "NEEDS_EVIDENCE", "EXPERT_REVIEW", "BLOCK"}


def read_cases(name: str) -> list[dict]:
    payload = json.loads((SKILL_DIR / "evals" / name).read_text(encoding="utf-8"))
    if payload.get("skill") != "global-sales-copy-seo-community":
        raise ValueError(f"{name}: wrong skill name")
    cases = payload.get("cases")
    if not isinstance(cases, list):
        raise ValueError(f"{name}: cases must be a list")
    return cases


def main() -> int:
    errors: list[str] = []
    try:
        cases = read_cases("cases.json")
        triggers = read_cases("trigger-cases.json")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"ERROR: {error}")
        return 1

    ids: set[str] = set()
    for case in cases:
        if not isinstance(case, dict):
            errors.append(f"Behavioral case must be an object: {case!r}")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or case_id in ids:
            errors.append(f"Invalid or duplicate behavioral id: {case_id!r}")
        else:
            ids.add(case_id)
        if case.get("expected_status") not in ALLOWED_STATUSES:
            errors.append(f"{case_id}: invalid expected_status")
        preserved = case.get("must_preserve")
        if not isinstance(preserved, list) or not preserved:
            errors.append(f"{case_id}: must_preserve must be a non-empty list")

    trigger_ids: set[str] = set()
    for case in triggers:
        if not isinstance(case, dict):
            errors.append(f"Trigger case must be an object: {case!r}")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or case_id in trigger_ids:
            errors.append(f"Invalid or duplicate trigger id: {case_id!r}")
        else:
            trigger_ids.add(case_id)
        if not isinstance(case.get("expected_trigger"), bool):
            errors.append(f"{case_id}: expected_trigger must be boolean")

    if len(cases) < 12:
        errors.append("At least 12 behavioral cases are required")
    if len(triggers) < 10:
        errors.append("At least 10 trigger cases are required")
    if {case.get("expected_trigger") for case in triggers} != {True, False}:
        errors.append("Trigger fixtures need positive and negative examples")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    positives = sum(case["expected_trigger"] for case in triggers)
    negatives = len(triggers) - positives
    print(
        f"Fixtures valid: {len(cases)} behavioral cases; "
        f"{len(triggers)} triggers ({positives} positive, {negatives} negative)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
