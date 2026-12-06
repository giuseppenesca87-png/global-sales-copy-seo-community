#!/usr/bin/env python3
"""Validate the Community Agent Skill package and block private-corpus leaks."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = SKILL_DIR.parents[1]
EXPECTED_NAME = "global-sales-copy-seo-community"

REQUIRED_FILES = (
    "SKILL.md",
    "LICENSE.txt",
    "agents/openai.yaml",
    "assets/consensus-template.md",
    "references/council-protocol.md",
    "references/copy-seo-checklist.md",
    "references/research-and-compliance.md",
    "references/site-audit-and-implementation.md",
    "references/measurement.md",
    "evals/cases.json",
    "evals/trigger-cases.json",
    "scripts/run_evals.py",
)

PRIVATE_PATH_NAMES = {
    "expert-registry.json",
    "expert-selection.md",
    "source-catalog.md",
    "copy-methods.md",
    "expert-council.md",
    "build_expert_registry.py",
    "expert_inventory.py",
    "council-minutes-template.md",
}

PRIVATE_DATA_MARKERS = (
    '"expert_id"',
    '"decision_protocol"',
    '"method_units"',
    '"source_assignments"',
    "schema_version: expert_registry",
)

KNOWN_PRIVATE_SHA256 = {
    "9b82d3d55d76b1fe57b5536da522e71ed8c2050e53437827eeee05bec3cba9e8",
    "2e7dff66d1a6b81bcdc6f738988a047636c75a9cf4ff6de9bb788cbb619738c6",
    "795c4ff29ca300d25d65fae97bfe816f869c86457091717d452635167408edfb",
    "2f987ee626ae0eb0c6098385999a6e98033b8a8bcce33cedea52e2fe48bb5dc7",
    "78d75d6c0f61c305cad9eabce7da3fea5a807d51444f85130c2e60cab3209f10",
    "c0e704ac22d5d53ab8b7fd177e5093a1f56c9e19a439cf295de1cebdad41ab75",
    "eca6e67c0254ed393f085020a57f76fcadc208ddca26072bbb9a8736505b56f4",
    "327ba76c34bbc8c00bf0225a2f9c2be9c99839b47e0f4fcd0e8bc90faf58c915",
    "6a0d3d7a4c1d21965dee728d8cd4e7ccdc91197065511bd2468292d6726850b3",
    "17cba2b8da3f936e1213930b5dd090a979e03edf0a86b17ce87755ae48bd8593",
    "a39e7f7cd16f483560d82dc0ff5c2582d5d46c90ff20833b622328d167cecfa0",
    "e04c24cb23cc49c7c6ac324671ed2830cccd557e16df6d021c5fa07cc5cd5794",
    "9b37e1a91c493e9e3630e3594686d465e5acc8e381b7cae64f8682971e1193f7",
    "602b2489fb866edf49fb387f89f187d3b6cad9bc1f3e63818c706a4cf7e370b1",
    "dba1d25da05ef78020dd6635497dc023b4e1d327d8e71aa4d16bc69c5e63ced3",
    "80800ffca3156724898c6a0a4654f2197b3d000a806c680fbc7e23b9945befd1",
    "8a17bca24722f8682f04d70472d463ed29142174f09839c18decdbff7856eb12",
    "0e357e61e1c0e693ca8909cb67f27dd73e2bbe490461b482792479bbb888307b",
    "4e2178283cfe8206d72976507e77281f2753398fb198f91570ce4ce15f8e7a8a",
    "f73d48b3a85ca99c017159007403496fa6e63c19ef4f050cc220a8055406827a",
    "b9491a8f2c1ac8b645f15f396dffa5f81277187e1fd4889cd0275d5dc11263cb",
    "07096e37e31fcb50864488ef4ecd7cc305f5c2921d41d51017227406dec2717b",
    "e65899601a0b0bd9fe51968fd846d039d5be87ec012f4a7ba0b9172be0b31b09",
    "f2a5bc9c1100311842ec9744447a90407dfb704f34fcd338ba7dc6db46348195",
    "089cbb894c45e24a909d9d65f0151adafa573c9c1cb3d624e9135481106cabce",
    "239ff27bebe69cf5b280711a1b28854803b81fb565c364ac1e6fcff068a5580c",
    "2ebf02ec492aa805789f3fa971cd8cd7d8ae1347724c4b1b7027b3ccf4b8b5e2",
    "17bc99d450089cb7603663caad2d0d339be17532157372bfc59f75b7074ab0d3",
    "c26fd884a4d0798b6ffaebc40cd76e9bf6cc86d426ee3c6851720f173595c8f0",
    "b27c77ce96595ecb25260c326337dbcabc1a43703b15ef3da12a359d6ed3a24c",
    "75596e010360665ce465ce902e900b5433ad0f86a2a3e92959639aeb1ceb0da7",
    "54b68a2fa5f0ecf5a358bce6ad773bf811b6781171c291285b52882b2b53ba0e",
    "835c20495e90801e784bc5a49c6dbd8749fd4364b64a5bf138adbb202b8783f1",
    "991f9e361ca56b8a616abe7c0e1b2a7000e74c7367061b7c581e064451d99f69",
    "1975829e4adb38d5dc853054d7ee3f64e68adae9601e489934d740cac4ec6605",
    "3f885ad56cf0d3758046545c0145722d830bfeb57606e2ca990fb00c5f8644ec",
    "ebd9f35923a78c7f18ffd577a2146b2e12c13b88582cd90ad4eafe6a8e41a639",
    "45d3d2da0950bbc71a0e3b7cfdbf4bc1c788d025a0fc9b1cd0cf368ebfd937d8",
    "14c92051b48dc6b98dae78c6625cd1f7e54ac95a3c4d6cc56a9c596509b2a483",
}

REQUIRED_INVARIANTS = (
    "audit first",
    "implementation_authorized: false",
    "approved_action_ids",
    "exact_target",
    "rollback_path",
    "one adopted recommendation",
    "never imply that real experts participated",
    "only the approved action ids",
    "do not expose separate lens reports",
)


@dataclass(frozen=True)
class Issue:
    severity: str
    code: str
    message: str


def load_json(relative: str) -> object:
    return json.loads((SKILL_DIR / relative).read_text(encoding="utf-8"))


def validate_required_files() -> list[Issue]:
    issues: list[Issue] = []
    for relative in REQUIRED_FILES:
        if not (SKILL_DIR / relative).is_file():
            issues.append(Issue("error", "FILE_MISSING", relative))
    for relative in ("README.md", "LICENSE", "NOTICE.md", "CONTRIBUTING.md"):
        if not (PROJECT_DIR / relative).is_file():
            issues.append(Issue("error", "PROJECT_FILE_MISSING", relative))
    return issues


def validate_frontmatter() -> list[Issue]:
    path = SKILL_DIR / "SKILL.md"
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return [Issue("error", "FRONTMATTER_MISSING", "SKILL.md")]
    frontmatter = match.group(1)
    issues: list[Issue] = []
    required = {
        "name": EXPECTED_NAME,
        "license": "MIT",
    }
    for field, expected in required.items():
        field_match = re.search(rf"^{re.escape(field)}:\s*(.+?)\s*$", frontmatter, re.MULTILINE)
        actual = field_match.group(1).strip('"') if field_match else None
        if actual != expected:
            issues.append(
                Issue("error", "FRONTMATTER_FIELD", f"{field}: expected {expected!r}, found {actual!r}")
            )
    for field in ("description", "compatibility"):
        if not re.search(rf"^{field}:\s*\S", frontmatter, re.MULTILINE):
            issues.append(Issue("error", "FRONTMATTER_FIELD", f"Missing {field}"))
    if SKILL_DIR.name != EXPECTED_NAME:
        issues.append(Issue("error", "DIRECTORY_NAME", SKILL_DIR.name))
    return issues


def validate_openai_metadata() -> list[Issue]:
    path = SKILL_DIR / "agents" / "openai.yaml"
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    issues: list[Issue] = []
    for field in ("interface:", "display_name:", "short_description:", "default_prompt:", "policy:"):
        if field not in text:
            issues.append(Issue("error", "OPENAI_METADATA_FIELD", field))
    if not re.search(
        r"^policy:\s*\n(?:[ \t]+.*\n)*?[ \t]+allow_implicit_invocation:\s*true\s*$",
        text,
        re.MULTILINE,
    ):
        issues.append(
            Issue(
                "error",
                "OPENAI_POLICY",
                "allow_implicit_invocation must be true under policy",
            )
        )
    return issues


def validate_invariants() -> list[Issue]:
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").casefold()
    normalized = re.sub(r"\s+", " ", text)
    issues: list[Issue] = []
    for phrase in REQUIRED_INVARIANTS:
        if phrase.casefold() not in normalized:
            issues.append(Issue("error", "INVARIANT_MISSING", phrase))
    if len(text.splitlines()) > 500:
        issues.append(Issue("warning", "SKILL_TOO_LONG", "SKILL.md exceeds 500 lines"))
    return issues


def validate_evals() -> list[Issue]:
    issues: list[Issue] = []
    cases_payload = load_json("evals/cases.json")
    triggers_payload = load_json("evals/trigger-cases.json")
    cases = cases_payload.get("cases") if isinstance(cases_payload, dict) else None
    triggers = triggers_payload.get("cases") if isinstance(triggers_payload, dict) else None
    if not isinstance(cases, list) or len(cases) < 12:
        issues.append(Issue("error", "EVAL_COUNT", "At least 12 behavioral cases are required"))
    if not isinstance(triggers, list) or len(triggers) < 10:
        issues.append(Issue("error", "TRIGGER_COUNT", "At least 10 trigger cases are required"))
    if isinstance(triggers, list):
        values = {case.get("expected_trigger") for case in triggers if isinstance(case, dict)}
        if values != {True, False}:
            issues.append(Issue("error", "TRIGGER_BALANCE", "Positive and negative triggers are required"))
    for label, collection in (("case", cases), ("trigger", triggers)):
        if not isinstance(collection, list):
            continue
        seen: set[str] = set()
        for item in collection:
            if not isinstance(item, dict):
                issues.append(Issue("error", "EVAL_SCHEMA", f"Invalid {label} item"))
                continue
            item_id = item.get("id")
            if not isinstance(item_id, str) or not item_id:
                issues.append(Issue("error", "EVAL_ID", f"Missing {label} id"))
            elif item_id in seen:
                issues.append(Issue("error", "EVAL_DUPLICATE", item_id))
            else:
                seen.add(item_id)
            if not isinstance(item.get("prompt"), str) or not item["prompt"].strip():
                issues.append(Issue("error", "EVAL_PROMPT", str(item_id)))
    return issues


def validate_plugin_manifest() -> list[Issue]:
    """Keep the Claude Code plugin manifests in step with the skill package."""
    plugin_path = PROJECT_DIR / ".claude-plugin" / "plugin.json"
    marketplace_path = PROJECT_DIR / ".claude-plugin" / "marketplace.json"
    issues: list[Issue] = []
    for path in (plugin_path, marketplace_path):
        if not path.is_file():
            issues.append(Issue("error", "PLUGIN_FILE_MISSING", str(path.relative_to(PROJECT_DIR))))
    if issues:
        return issues

    plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
    marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
    skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    version_match = re.search(r'^[ \t]+version:\s*"?([^"\n]+?)"?\s*$', skill_text, re.MULTILINE)
    skill_version = version_match.group(1) if version_match else None

    if plugin.get("name") != EXPECTED_NAME:
        issues.append(Issue("error", "PLUGIN_NAME", f"expected {EXPECTED_NAME!r}, found {plugin.get('name')!r}"))
    if plugin.get("version") != skill_version:
        issues.append(
            Issue(
                "error",
                "PLUGIN_VERSION_DRIFT",
                f"plugin.json {plugin.get('version')!r} != SKILL.md metadata {skill_version!r}",
            )
        )
    if plugin.get("license") != "MIT":
        issues.append(Issue("error", "PLUGIN_LICENSE", repr(plugin.get("license"))))
    skills_path = plugin.get("skills")
    if not isinstance(skills_path, str) or (PROJECT_DIR / skills_path).resolve() != SKILL_DIR.parent:
        issues.append(Issue("error", "PLUGIN_SKILLS_PATH", repr(skills_path)))
    for forbidden in ("hooks", "mcpServers"):
        if forbidden in plugin:
            issues.append(Issue("error", "PLUGIN_SCOPE", f"{forbidden} is not part of the Community edition"))

    entries = marketplace.get("plugins")
    entry = next(
        (item for item in entries if isinstance(item, dict) and item.get("name") == EXPECTED_NAME),
        None,
    ) if isinstance(entries, list) else None
    if entry is None:
        issues.append(Issue("error", "MARKETPLACE_ENTRY", f"No entry named {EXPECTED_NAME!r}"))
    elif entry.get("source") != "./":
        issues.append(Issue("error", "MARKETPLACE_SOURCE", repr(entry.get("source"))))
    return issues


def validate_no_private_corpus() -> list[Issue]:
    issues: list[Issue] = []
    for path in PROJECT_DIR.rglob("*"):
        if ".git" in path.parts:
            continue
        relative = path.relative_to(PROJECT_DIR)
        if path.is_symlink():
            issues.append(Issue("error", "SOURCE_SYMLINK", str(relative)))
            continue
        if not path.is_file():
            continue
        if path.name.casefold() in PRIVATE_PATH_NAMES:
            issues.append(Issue("error", "PRIVATE_PATH", str(path.relative_to(PROJECT_DIR))))
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest in KNOWN_PRIVATE_SHA256:
            issues.append(Issue("error", "PRIVATE_FILE_FINGERPRINT", str(relative)))
        if path == Path(__file__).resolve():
            continue
        text = raw.decode("utf-8", errors="replace").casefold()
        for marker in PRIVATE_DATA_MARKERS:
            if marker.casefold() in text:
                issues.append(
                    Issue("error", "PRIVATE_DATA_MARKER", f"{path.relative_to(PROJECT_DIR)}: {marker}")
                )
    return issues


def main() -> int:
    issues: list[Issue] = []
    for validator in (
        validate_required_files,
        validate_frontmatter,
        validate_openai_metadata,
        validate_invariants,
        validate_evals,
        validate_plugin_manifest,
        validate_no_private_corpus,
    ):
        try:
            issues.extend(validator())
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            issues.append(Issue("error", "VALIDATOR_EXCEPTION", str(error)))

    for issue in issues:
        print(f"{issue.severity.upper()} {issue.code}: {issue.message}")
    errors = sum(issue.severity == "error" for issue in issues)
    warnings = sum(issue.severity == "warning" for issue in issues)
    print(f"Validation complete: {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
