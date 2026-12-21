---
date: 2026-12-21
status: accepted
---

# Make no predictions from current SAT scores

## Context
The data are from the mid-1990s and use the SAT scale in place before the 1995
recentering. The notebook predicted Truman State's graduation rate from its
current SAT score (1190), which is on a different scale. The spreadsheet does
not state a year; the dating comes from the project author.

## Options considered
1. Keep the prediction with a caveat.
2. Remove the prediction, the marker on the plots and the related comparison.

## Decision
Option 2.

## Reasoning
The two scales are not comparable, so the number has no valid reading, and a
caveat is easily lost when a figure is reused.

## Consequences
- The README, [[methodology]] and the notebook carry a data limitations note.
- `predict_grad_rate()` in the notebook is valid only for pre-1995 scores.
- Predictions for current institutions need a refit on current-scale data.

See also: [[additive-model-headline]]
