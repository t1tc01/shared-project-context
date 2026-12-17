#!/usr/bin/env python3
"""Lightweight structure and local Markdown-link validator."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md", ".project/onboarding.md", ".project/ai-workflow.md",
    ".project/knowledge-governance.md", "docs/00-project/project-index.md",
    "docs/00-project/project-overview.md", "docs/00-project/business-context.md",
    "docs/01-architecture/system-context.md", "docs/01-architecture/component-map.md",
    "docs/03-engineering/local-development.md", "docs/03-engineering/testing-strategy.md",
    "docs/05-project-state/current-state.md",
]
errors, warnings = [], []
for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"Missing required file: {rel}")

link_re = re.compile(r"(?<!)\[[^\]]*\]\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        target = target.strip().split("#", 1)[0].split("?", 1)[0]
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"Broken link: {md.relative_to(ROOT)} -> {target}")

for rel in ["docs/00-project/project-overview.md", "docs/00-project/business-context.md"]:
    p = ROOT / rel
    if p.exists():
        body = p.read_text(encoding="utf-8")
        if re.search(r"\\[(PROJECT_NAME|WHAT IT DOES|ACTOR|WORKFLOW_NAME)\\]", body):
            warnings.append(f"Template placeholders remain: {rel}")
        if "status: accepted" in body.lower() and re.search(r"\bTBD\b", body):
            errors.append(f"Accepted document contains TBD: {rel}")

for msg in warnings:
    print("WARNING:", msg)
for msg in errors:
    print("ERROR:", msg)
if errors:
    print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).")
    sys.exit(1)
print(f"Validation passed: {len(REQUIRED)} required files checked; {len(warnings)} warning(s).")
