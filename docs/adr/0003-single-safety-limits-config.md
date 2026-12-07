# ADR-0003: Single safety-limits config file

- **Status:** Accepted
- **Date:** 2026-05-14
- **Drafted-by:** agent (for Heidi Wang)
- **Approved-by:** Heidi Wang
- **Changes CONSTRAINTS.md:** yes (C1)

## Context
During hallway testing, a robot moved faster than expected. The planner had its own
`MAX_SPEED` constant that differed from the value in the config file.

## Decision
All speed and force limits live only in `config/safety_limits.yaml`. Code reads them
through `src/motion/limits.py`. No other file may define them.

## Why
One place to audit and one place to change. We gave up the convenience of local constants.

## Alternatives considered
- Constants in each module: this is what caused the incident.
- Limits in a database: harder to review in a pull request.
