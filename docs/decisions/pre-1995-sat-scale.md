---
date: 2026-12-21
status: accepted
---

# Make no predictions from current SAT scores

## Context
The data are from the mid-1990s and use the SAT scale in place before the 1995
recentering. The spreadsheet does not state a year; the dating comes from the
project author. The notebook predicted Truman State's graduation rate from an SAT
score of 1190, which was believed to be a current score.

## Options considered
1. Keep predictions from current scores, with a caveat.
2. Make no predictions from current scores.

## Decision
Option 2.

## Reasoning
The two scales are not comparable, so the number has no valid reading, and a
caveat is easily lost when a figure is reused.

## Consequences
- The Truman State prediction was removed, then restored (see Correction).
- The README, [[methodology]] and the notebook carry a data limitations note.
- `predict_grad_rate()` in the notebook is valid only for pre-1995 scores.
- Predictions for current institutions need a refit on current-scale data.

## Correction (2026-12-21)
The 1190 is not a current score. The assignment that supplied the data gives it as
Truman's score "at the time of these data", a rough equivalent of its mean ACT
score of 26, with an actual graduation rate of 76%. The rule above still holds, but
it never applied to this example, so the example is back in the notebook, the README
and [[methodology]]. It now shows prediction intervals and both models.

See also: [[additive-model-headline]]
