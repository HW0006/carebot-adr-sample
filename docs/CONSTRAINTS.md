# Constraints: true today

<!-- Owner: Heidi Wang · Last reviewed: 2026-12-06
     Rules: one line per rule, one line of reason, how it's enforced, which ADR it came from.
     Edit in place. Delete rules that are no longer true. Review monthly. -->

### C1. Safety limits live only in `config/safety_limits.yaml`
- **Why:** One place to audit robot speed and force. Scattered constants caused a near-miss in testing.
- **Enforced by:** `check_constraints.py` (no `MAX_SPEED` / `MAX_FORCE` assignments in `src/`)
- **Source:** ADR-0003

### C2. Never log patient names
- **Why:** Privacy law (HIPAA). Logs are shipped to third-party tools.
- **Enforced by:** `check_constraints.py` (no `patient_name` inside logging calls)
- **Source:** ADR-0004

### C3. Billing uses raw SQL, not the ORM
- **Why:** Auditors need to see the exact query that wrote each charge.
- **Enforced by:** `check_constraints.py` (no `sqlalchemy.orm` import in `src/billing/`)
- **Source:** ADR-0002

### C4. Every ADR is signed by a human
- **Why:** Accountability. An agent can draft a decision but can't own it.
- **Enforced by:** `check_constraints.py` + CODEOWNERS on `docs/adr/`
- **Source:** ADR-0005
