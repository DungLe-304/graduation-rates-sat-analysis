---
date: 2026-12-21
status: accepted
---

# Use the additive model as the main result

## Context
The project led with separate regressions and an interaction test
(p = 0.175). The largest effect in the data, the gap between public and private
colleges at the same SAT score, was not reported.

## Options considered
1. Keep the interaction test as the headline.
2. Lead with `graduation_rate ~ sat_total + sector` and report the interaction
   as a check of its equal-slopes assumption.
3. Option 2, but drop University of Missouri at Rolla, the most influential
   public school.

## Decision
Option 2. All 47 schools stay in the analysis.

## Reasoning
- The additive model answers the clearer question: at the same SAT, public
  colleges graduate about 18.5 points fewer students (p < 0.001).
- The gap holds without the 9 imputed schools (−17.06 points, p = 0.0013) and
  without Rolla (−17.11 points, p = 0.0002).
- Nothing suggests that the Rolla record is an error, so dropping it is not
  justified.

## Consequences
- The interaction is described as not significant, with a caution: without
  Rolla its p-value falls to 0.034.
- Without United States Military Academy the same p-value rises to 0.58, so the
  test depends on single schools in both directions.
- "p < 0.001" applies only to the full sample, not to n = 38.

See also: [[methodology]], [[pre-1995-sat-scale]]
