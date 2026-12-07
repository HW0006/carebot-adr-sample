# ADR-0001: Use SQLite for fleet telemetry

- **Status:** Superseded by ADR-0006
- **Date:** 2026-03-02
- **Drafted-by:** Heidi Wang
- **Approved-by:** Heidi Wang
- **Changes CONSTRAINTS.md:** no

## Context
Prototype with 3 robots. We needed somewhere to store telemetry fast.

## Decision
Store telemetry in a local SQLite file.

## Why
No setup and good enough for 3 robots. We accepted that it won't scale.

## Alternatives considered
- Postgres: more setup than the prototype needed at the time.

> This is the kind of record that trips up agents. It is still here for history,
> but its decision is no longer true. Agents don't load `docs/adr/`, so they won't follow it.
