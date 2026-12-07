# ADR-0006: Move telemetry to Postgres

- **Status:** Accepted
- **Date:** 2026-10-20
- **Drafted-by:** Heidi Wang
- **Approved-by:** Heidi Wang
- **Changes CONSTRAINTS.md:** no
- **Supersedes:** ADR-0001

## Context
The fleet grew to 40 robots. SQLite locked under concurrent writes.

## Decision
Telemetry moves to Postgres.

## Why
It handles concurrent writes and our team already runs it. We accepted the extra setup.

## Alternatives considered
- A time-series database: better long term, but a new tool to learn now.
