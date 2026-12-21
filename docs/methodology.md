# Methodology & Analysis Write-up

**Project:** Graduation Rates vs. SAT Scores — Public vs. Private Colleges  
**Author:** Tony Le  
**Dataset:** 47 U.S. colleges (20 public, 27 private)

---

## 1. Research Question

1. At the same SAT score, do public and private U.S. colleges have different graduation rates?
2. Does the relationship between SAT scores and graduation rates differ between the two sectors? That is, does institutional sector moderate the association?

---

## 2. Data

### Source
The data come from STAT 190 Case Study #3, "College Graduation Rates" (Carol Thatcher, Truman State University, February 2025). The assignment describes them as a sample of 20 public and 27 private institutions, about 2% and 1% of each sector. It does not name an original source or say how the schools were chosen.

The data cover 47 U.S. institutions, covering:
- Graduation rate (%). The source does not say whether this is a 4-, 5- or 6-year rate
- Combined SAT score (Math + Verbal)
- Institutional sector (Public / Private)

The data are from the mid-1990s, and SAT scores are on the scale used before the 1995 recentering (see Section 6).

### Data Cleaning
Raw data were loaded from `GradRates.xlsx`. The following steps were applied:

1. **Column standardization** — renamed columns to `snake_case` for consistency
2. **SAT imputation** — nine institutions (7 public, 2 private) have SAT scores imputed from ACT. The imputation was already present in the original data source, which marks these rows with `*` and the note "*imputed from average ACT score". The source does not document the conversion method. These records are flagged with `sat_imputed = 1`
3. **Outlier inspection** — no records were removed; all values fell within plausible ranges

`src/clean_data.py` applies these steps and writes `data/grad_rates_clean.csv`.

---

## 3. Exploratory Data Analysis

Separate scatter plots and summary statistics were computed for public and private institutions. Both sectors displayed a positive, roughly linear relationship between SAT total and graduation rate, supporting the appropriateness of linear regression.

**Summary statistics:**

| Metric | Public (n=20) | Private (n=27) |
|--------|--------------|----------------|
| Mean graduation rate (SD) | 49.1% (18.0) | 72.9% (16.0) |
| Graduation rate range | 25–95% | 39–100% |
| Mean SAT total (SD) | 966.6 (121.7) | 1036.4 (148.5) |
| SAT total range | 785–1240 | 780–1410 |

---

## 4. Methods

### 4.1 Pearson Correlation

Pearson's r was computed separately for each sector to quantify the strength of the linear association before fitting regression models.

### 4.2 Separate OLS Regressions

Individual ordinary least squares (OLS) models were fit for each sector:

```
graduation_rate ~ sat_total    [Public only]
graduation_rate ~ sat_total    [Private only]
```

This allows comparison of intercepts and slopes across sectors without imposing any interaction constraint.

### 4.3 Additive Model (Main Analysis)

A single model with a common SAT slope and a sector term was fit to all 47 schools:

```
graduation_rate ~ sat_total + sector
```

The sector coefficient is the difference in graduation rate between public and private institutions at the same SAT score. The model assumes equal slopes, which Section 4.4 tests.

### 4.4 ANCOVA-Style Interaction Model

A single model with an interaction term was fit to formally test whether the slopes differ across sectors:

```
graduation_rate ~ sat_total + sector + sat_total:sector
```

The interaction term coefficient (`sat_total:sector`) captures the slope difference between public and private institutions. A significant p-value (< 0.05) would indicate that sector moderates the SAT–graduation relationship.

### 4.5 Influence Analysis

The models were refitted without the most influential public schools, and the additive model was refitted 47 times, leaving out one school each time.

### 4.6 Sensitivity Analysis

To assess robustness, the full analysis was repeated excluding all nine records with imputed SAT values (`sat_imputed = 1`). Results were compared to the full-sample analysis.

---

## 5. Results

### Main Result: Additive Model

| Term | Coefficient | 95% CI | p-value |
|------|-------------|--------|---------|
| `sector[Public]` | −18.51 | −26.76 to −10.25 | < 0.001 |
| `sat_total` | +0.0756 | +0.0463 to +0.1049 | < 0.001 |

R² = 0.589, n = 47.

**At the same SAT score, public colleges graduate about 18.5 percentage points fewer students than private colleges (p < 0.001).**

### Pearson Correlation

| Sector | r | p-value |
|--------|---|---------|
| Public | 0.701 | 0.0006 |
| Private | 0.572 | 0.0018 |

Both correlations are statistically significant (α = 0.05) in the full sample. The private correlation is stable: leaving out any one private school keeps r between 0.512 and 0.624 (p ≤ 0.0075). The public correlation is not: it rests on two schools (see Regression Diagnostics).

### OLS Regression Coefficients

| Sector | Intercept | Slope | Interpretation |
|--------|-----------|-------|----------------|
| Public | −51.385 | +0.1040 | Each +1 SAT point → +0.104 pp graduation rate |
| Private | +8.939 | +0.0617 | Each +1 SAT point → +0.062 pp graduation rate |

The public slope is steeper in this sample, but the interaction test below shows that the difference is not statistically significant.

### Interaction Test

| Term | Coefficient | p-value |
|------|-------------|---------|
| `sat_total:sector[Public]` | +0.0423 | 0.175 |

The interaction term is **not statistically significant** (p = 0.175 > 0.05). We fail to reject the null hypothesis that the slopes are equal across sectors. While public colleges exhibit a descriptively steeper slope, this difference is not reliably distinguishable from sampling variability given the current dataset size.

### Regression Diagnostics

Residuals vs. Fitted and Q-Q plots were inspected for the interaction model and show no severe violations of linearity, homoscedasticity, or normality. Cook's Distance was computed for every model:

| Model | Largest Cook's Distance | School |
|-------|-------------------------|--------|
| Additive | 0.21 | United States Military Academy |
| Interaction | 0.37 | University of Missouri at Rolla |
| Public only | 0.75 | University of Missouri at Rolla |
| Private only | 0.25 | California Institute of Technology |

Only three public schools have an SAT score above 1017: College of William and Mary (1240), United States Military Academy (1211) and University of Missouri at Rolla (1202). They have a strong influence on the public-only slope and on the interaction test:

| Schools left out | Public r (p-value) | Additive gap | Interaction p-value |
|------------------|--------------------|--------------|---------------------|
| None | 0.701 (0.0006) | −18.51 | 0.175 |
| University of Missouri at Rolla | 0.788 (0.0001) | −17.11 | 0.034 |
| United States Military Academy | 0.592 (0.0075) | −20.69 | 0.581 |
| College of William and Mary | 0.572 (0.0104) | −20.46 | 0.554 |
| United States Military Academy and College of William and Mary | 0.230 (0.3587) | −23.35 | 0.345 |

- **The main result is robust.** The additive gap has p < 0.001 in every row, and leaving out any one of the 47 schools keeps it between −17.11 and −20.69 points.
- **The public correlation is not.** Without the two schools with high SAT scores and high graduation rates, it is weak and not significant. Too few public schools have high SAT scores to establish the relationship in that sector.
- **The interaction test is not.** Its p-value moves in either direction depending on which school is left out, so it is not evidence that the slopes differ or that they are equal.

There is no reason to treat any of these records as errors, so all of them stay in the analysis.

### Sensitivity Analysis

Excluding all nine imputed records (n = 38: 13 public, 25 private) gave coefficients with the same direction and similar magnitude:

| Quantity | Full sample (n = 47) | Observed SAT only (n = 38) |
|----------|----------------------|----------------------------|
| Public: r (p-value) | 0.701 (0.0006) | 0.719 (0.0057) |
| Public: slope | +0.1040 | +0.1082 |
| Private: r (p-value) | 0.572 (0.0018) | 0.553 (0.0042) |
| Private: slope | +0.0617 | +0.0581 |
| Additive model: public gap (p-value) | −18.51 (< 0.001) | −17.06 (0.0013) |
| Interaction p-value | 0.175 | 0.163 |

The findings do not depend on the imputed scores.

### Example: Truman State University

Truman State is a public university outside the dataset. The assignment gives its SAT score at the time of these data as 1190, and its actual graduation rate as 76%. Truman used the ACT, so 1190 is a rough equivalent of its mean ACT score of 26.

| Model | Predicted | 95% prediction interval | Actual minus predicted |
|-------|-----------|-------------------------|------------------------|
| Public only | 72.3% | 41.6 to 103.1 | +3.7 |
| Additive | 66.0% | 37.5 to 94.5 | +10.0 |

Both intervals contain the actual rate, but they are about 60 points wide (the public-only one even passes 100%), so a single school is a weak check of the models.

---

## 6. Limitations

1. **Small sample (n = 47)** — Low statistical power limits the ability to detect small-to-moderate interaction effects. The non-significant interaction (p = 0.175) should be interpreted cautiously; a larger sample may yield a significant result.

2. **Cross-sectional design** — This analysis is observational and cross-sectional. Causal claims about SAT scores *causing* higher graduation rates are not supported.

3. **SAT imputation** — The source imputed SAT scores from average ACT scores by an undocumented method, which introduces measurement error for the nine affected institutions.

4. **Omitted variables** — Many institutional factors correlated with both SAT scores and graduation rates (selectivity, endowment, student support services) are not included. Coefficients should not be interpreted as causal effects.

5. **Temporal scope** — The data are from the mid-1990s and represent a single period; trends over time are not captured. Neither the source spreadsheet nor the assignment states a year; the date comes from the project author.

6. **SAT scale** — Scores are on the scale used before the 1995 recentering. They are not comparable with current SAT scores, so no prediction is made for any institution from its current score. The Truman State example uses a score from the time of the data.

---

## 7. Conclusion

At the same SAT score, public colleges in this sample graduate about 18.5 percentage points fewer students than private colleges (additive model, p < 0.001). The gap remains when the nine schools with imputed SAT scores are excluded (−17.1 points, p = 0.001), and when any single school is left out. SAT total is positively associated with graduation rates among private colleges. The same association among public colleges rests on two schools, so this sample does not establish it.

The SAT slope is steeper among public colleges in this sample, but the difference is not statistically significant (interaction p = 0.175), so the data do not show that sector changes the SAT–graduation relationship. The design is observational: the gap may reflect factors that were not measured, not sector itself.

---

## 8. Reproducibility

`src/clean_data.py` rebuilds the cleaned data from the spreadsheet, and `notebooks/analysis.ipynb` reproduces every analysis step from it. See `README.md` for setup instructions.
