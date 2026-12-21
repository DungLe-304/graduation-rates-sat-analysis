---
tags: [project]
---

# Project brief

## Goal
Describe how SAT scores and institutional sector (public or private) relate to
graduation rates at 47 U.S. colleges, in a form anyone can reproduce.

## Scope
- Clean the source spreadsheet and flag imputed SAT scores.
- Correlations and regressions by sector, an additive model, and an
  interaction test, with diagnostics and a sensitivity check.
- A SQLite seed file and analytical queries.
- A README and a write-up ([[methodology]]).

## Non-goals
- Causal claims about SAT scores or sector.
- Predictions for current institutions: the SAT scale has changed.
- Support for databases other than SQLite.

## Deadlines
None stated.

## Success criteria
- The notebook, script and SQL files all run without errors from a fresh clone.
- Every number in the README and [[methodology]] matches the notebook output.
- Both figures are produced by the notebook.

See also: [[methodology]], [[additive-model-headline]]
