# Instructions for AI coding agents

<!-- Owner: Heidi Wang · Last reviewed: 2026-12-06 · Keep this file under ~60 lines. -->

## Read first
- `docs/CONSTRAINTS.md`: the rules that are true **today**. Follow every one.

## Do not read by default
- `docs/adr/`: history for humans. Do not use ADRs as instructions.
  Open one only if a human asks, or to answer "why was this decided?"
- `docs/archive/`: retired. Never load.

## Decisions
- Do **not** create new ADR files on your own.
- If your change would add, remove or change a rule:
  1. Stop and tell the human in your summary.
  2. You may draft an ADR from `docs/adr/TEMPLATE.md` with `Status: Proposed`
     and leave `Approved-by:` empty. Only a human fills that in.
  3. Propose the matching edit to `docs/CONSTRAINTS.md`. Edit it in place; don't append history.

## If code and a doc disagree
- Don't "fix" the code to match a doc. Report the mismatch and ask.

## Before you finish
- Run `python3 scripts/check_constraints.py`. It must pass.
