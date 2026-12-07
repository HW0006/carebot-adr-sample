#!/usr/bin/env python3
"""Enforces docs/CONSTRAINTS.md. Run locally or in CI; exits 1 on any violation.

Author: Heidi Wang · 2026-12-06 · MIT License
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
problems: list[str] = []


def py_files(folder: Path):
    return sorted(folder.rglob("*.py")) if folder.exists() else []


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


# C1: safety limits only in config/safety_limits.yaml
limit_assign = re.compile(r"^\s*(MAX_SPEED|MAX_FORCE)\w*\s*=", re.IGNORECASE | re.MULTILINE)
for f in py_files(SRC):
    if limit_assign.search(f.read_text()):
        problems.append(f"C1: {rel(f)} defines a safety limit. Move it to config/safety_limits.yaml.")

# C2: never log patient names
log_with_name = re.compile(r"\b(log|logger|logging)\.\w+\([^)]*patient_name", re.IGNORECASE)
for f in py_files(SRC):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if log_with_name.search(line):
            problems.append(f"C2: {rel(f)}:{n} logs a patient name. Log patient_id instead.")

# C3: billing uses raw SQL, not the ORM
for f in py_files(SRC / "billing"):
    if re.search(r"sqlalchemy\.orm|from sqlalchemy import .*orm", f.read_text()):
        problems.append(f"C3: {rel(f)} imports the ORM. Billing must use raw SQL.")

# C4: every ADR (except template/index) is signed by a human
for f in sorted((ROOT / "docs" / "adr").glob("[0-9]*.md")):
    text = f.read_text()
    status = re.search(r"\*\*Status:\*\*\s*(.+)", text)
    approved = re.search(r"\*\*Approved-by:\*\*\s*(.*)", text)
    if not status:
        problems.append(f"C4: {rel(f)} has no Status line.")
        continue
    if status.group(1).strip().startswith("Proposed"):
        continue  # drafts may be unsigned
    name = approved.group(1).strip() if approved else ""
    if not name or name.startswith("<") or "agent" in name.lower():
        problems.append(f"C4: {rel(f)} is {status.group(1).strip()} but not approved by a named human.")

if problems:
    print("Constraint check FAILED:\n  " + "\n  ".join(problems))
    sys.exit(1)
print("Constraint check passed (C1–C4).")
