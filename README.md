# CareBot Fleet: a sample of decision records for an agent-heavy codebase

Author: Heidi Wang · Created: 2026-12-06 · License: MIT (see `LICENSE`)

This sample repo shows one way to keep **decision history for humans** and
**current rules for AI coding agents** in separate places, with the important rules
**enforced by CI** rather than left in a document.

The example product is a made-up care-robot fleet service.

## Credit

The core idea comes from **Lauren Tan ([@poteto](https://github.com/poteto))**: classic ADRs
cause more problems than they solve in agent-authored codebases, and rules that matter
should become checks (lints, types, tests) instead of prose. This repo is my worked
example of that idea; any mistakes in it are mine.

Related reading: Duncan Davidson, [Coding agents love decision records](https://duncandavidson.com/agents-love-decisions).

## The three layers

| Layer | File(s) | Audience | Changes how |
|---|---|---|---|
| 1. Decision history | `docs/adr/` | Humans, auditors, new hires | Append-only. A human signs every ADR. |
| 2. Current rules | `AGENTS.md`, `docs/CONSTRAINTS.md` | AI agents (and humans) | Edited in place. Dead rules get deleted. |
| 3. Enforcement | `scripts/check_constraints.py`, CI | The build | A rule that matters gets a check. |

Think of it like a hospital:
- **ADRs = the patient's chart history.** It's never erased, so you can see why each decision was made.
- **CONSTRAINTS.md = the whiteboard by the bed.** It shows only what's true today: "NPO", "fall risk", "allergic to penicillin".
- **CI checks = the pharmacy system** that blocks a penicillin order however the order was written.

A nurse starting a shift reads the whiteboard, not 40 pages of chart history.
An agent should do the same.

## How a decision flows

1. Someone (a human, or an agent drafting for a human) proposes a decision using `docs/adr/TEMPLATE.md`.
2. A named human reviews it and fills in `Approved-by:`. CODEOWNERS makes this required.
3. If the decision creates or changes a rule, update `docs/CONSTRAINTS.md` **in place**.
4. If the rule can be checked mechanically, add a check to `scripts/check_constraints.py`.
5. When a decision is replaced, mark the old ADR `Superseded by ADR-XXXX` and remove its rule
   from CONSTRAINTS.md. Agents never see it again.

## Try it

```bash
python3 scripts/check_constraints.py        # passes on this repo
```

Then break a rule (for example, add `MAX_SPEED_MPS = 3.0` to `src/motion/planner.py`) and run it
again to see the build fail.

## Files

```
AGENTS.md                      agent instructions: short, current, points to CONSTRAINTS.md
CLAUDE.md                      one line that points to AGENTS.md
docs/CONSTRAINTS.md            the rules that are true today, each with its reason and enforcement
docs/adr/                      human decision history (agents told not to load)
docs/archive/                  retired docs (agents told never to load)
scripts/check_constraints.py   CI enforcement
.github/workflows/constraints.yml
.github/CODEOWNERS             humans must approve ADR and CONSTRAINTS changes
.github/pull_request_template.md
```
