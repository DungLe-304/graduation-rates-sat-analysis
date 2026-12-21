# Graduation Rates vs. SAT Scores — Public vs. Private Colleges

[![CI](https://github.com/DungLe-304/graduation-rates-sat-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/DungLe-304/graduation-rates-sat-analysis/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%E2%80%933.13-blue?logo=python)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)
![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

An end-to-end statistical analysis pipeline examining the relationship between SAT scores and graduation rates across 47 U.S. colleges, segmented by institutional sector (public vs. private). The project covers data cleaning, exploratory analysis, OLS regression modeling, an additive model with sector, ANCOVA-style interaction testing, and SQL-based data exploration.

---

## 🎯 Research Question

> **At the same SAT score, do public and private colleges have different graduation rates? And does the relationship between SAT scores and graduation rates differ between the two sectors?**

---

## 🔑 Key Findings

### Main result: a large public–private gap at the same SAT

> **At the same SAT score, public colleges graduate about 18.5 percentage points fewer students than private colleges (p < 0.001).**

Model: `graduation_rate ~ sat_total + sector` (n = 47, R² = 0.589)

| Term | Estimate | 95% CI | p-value |
|------|----------|--------|---------|
| Public (vs. private) | −18.51 pp | −26.8 to −10.3 | < 0.001 |
| SAT total (per point) | +0.0756 pp | +0.046 to +0.105 | < 0.001 |

Without the 9 schools whose SAT was imputed (n = 38), the gap is −17.1 pp (p = 0.001). This is an association in observational data, not proof that sector causes the gap.

### The slopes do not differ significantly

Model: `graduation_rate ~ sat_total * sector`

The interaction term (the difference in SAT slope between sectors) is **not statistically significant** (p = 0.175). The data do not show that SAT relates to graduation rates differently in public and private colleges. This test depends heavily on single schools: p falls to 0.034 without University of Missouri at Rolla and rises to 0.58 without United States Military Academy. The main result above does not: leaving out any one school keeps the gap between −17.1 and −20.7 pp (see [diagnostics](docs/methodology.md#regression-diagnostics)).

### Within each sector

Across all 47 schools, higher SAT scores go with higher graduation rates in both sectors, but the evidence is much weaker for public colleges:

| Sector | n | r | p-value | Intercept | Slope (per SAT point) |
|--------|---|---|---------|-----------|-----------------------|
| Public | 20 | 0.701 | 0.0006 | −51.39 | +0.1040 |
| Private | 27 | 0.572 | 0.0018 | +8.94 | +0.0617 |

The public slope is steeper in this sample, but, as the interaction test shows, not significantly so.

**The public correlation rests on two schools.** Without United States Military Academy and College of William and Mary, it falls to r = 0.230 (p = 0.36, n = 18). Only three of the 20 public schools have an SAT score above 1017, so this sample cannot establish the public relationship on its own. The private correlation stays significant when any one private school is left out (r from 0.51 to 0.62).

### Example: Truman State University

Truman State is a public university outside the dataset. The source gives its SAT score at the time of these data as 1190 (a rough equivalent of its mean ACT score, 26) and its actual graduation rate as 76%.

| Model | Predicted | 95% prediction interval | Actual minus predicted |
|-------|-----------|-------------------------|------------------------|
| Public only | 72.3% | 41.6 to 103.1 | +3.7 pp |
| Additive | 66.0% | 37.5 to 94.5 | +10.0 pp |

Both intervals contain the actual rate, but they are so wide that one school says little about how good the models are.

---

## 📦 Data

**Source:** STAT 190 Case Study #3, "College Graduation Rates" (Carol Thatcher, Truman State University, February 2025). The assignment describes the data as a sample of 20 public and 27 private institutions, and does not name an original source.

| File | Description |
|------|-------------|
| `data/GradRates.xlsx` | Raw dataset (47 colleges) |
| `data/grad_rates_clean.csv` | Cleaned, analysis-ready CSV |
| `sql/grad_rates.sql` | SQL seed file (`grad_rates` table + INSERTs) |

**Schema:**

| Column | Type | Description |
|--------|------|-------------|
| `sector` | TEXT | `Public` or `Private` |
| `graduation_rate` | REAL | Graduation rate (%); the source does not state the time window |
| `sat_total` | INTEGER | SAT Math + Verbal combined score |
| `sat_imputed` | INTEGER | `1` = SAT was imputed from the average ACT score in the source |

> **Note on imputation:** 9 colleges (7 public, 2 private) have SAT scores imputed from ACT. The imputation comes from the original data source, which marks these rows with `*` and the note "*imputed from average ACT score". It does not say how the conversion was done. A sensitivity analysis excluding all 9 (n = 38) is included in the notebook and yields consistent results.

### ⚠️ Data Limitations

- **Old data, old SAT scale.** The data are from the mid-1990s and use the SAT scale in place before the 1995 recentering. These scores are **not comparable with current SAT scores**, so the models must not be used to predict graduation rates from a current score.
- **Undated source.** Neither the spreadsheet nor the assignment states a year. The mid-1990s date comes from the project author.
- **Small, observational sample.** 47 colleges, with no controls beyond SAT and sector. The results are associations, not causal effects.

---

## 📊 Figures

**Scatter plot with sector-specific regression fits:**

![Scatter with regression fits](figures/scatter_with_fits.png)

Generated by section 5 of `notebooks/analysis.ipynb`.

---

## 🗂️ Repository Structure

```
graduation-rates-sat-analysis/
├── .github/
│   └── workflows/
│       └── ci.yml                       # Runs the checks on every push and pull request
├── data/
│   ├── GradRates.xlsx                   # Raw data
│   └── grad_rates_clean.csv             # Cleaned data
├── docs/
│   ├── decisions/                       # Design decisions and the reasons for them
│   │   ├── _template.md                 # Template for new decision notes
│   │   ├── additive-model-headline.md   # Why the additive model is the main result
│   │   └── pre-1995-sat-scale.md        # Why there are no predictions from current SAT scores
│   ├── methodology.md                   # Analysis methodology & write-up
│   └── project-brief.md                 # Goal, scope and success criteria
├── figures/
│   ├── diagnostics.png                  # Regression diagnostics (from the notebook)
│   └── scatter_with_fits.png            # Main visualization (from the notebook)
├── notebooks/
│   └── analysis.ipynb                   # Full reproducible analysis
├── scripts/
│   └── verify_results.py                # Check: numbers in the docs vs. refitted models
├── sql/
│   ├── analysis_queries.sql             # Analytical SQL queries
│   └── grad_rates.sql                   # Seed file (schema + data)
├── src/
│   ├── clean_data.py                    # Script: Excel → cleaned CSV
│   └── generate_sql.py                  # Script: Excel → SQL seed
├── .gitignore
├── AGENTS.md                            # Rules and commands for AI coding agents
├── CLAUDE.md                            # Claude Code entry point; imports AGENTS.md
├── LICENSE
├── README.md
└── requirements.txt                     # Pinned Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 to 3.13 (the pinned versions do not install on 3.14)
- Jupyter Lab (installed from `requirements.txt`)

### Setup

```bash
# Clone the repo
git clone https://github.com/DungLe-304/graduation-rates-sat-analysis.git
cd graduation-rates-sat-analysis

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Regenerate the cleaned CSV and the SQL seed file from source data
python3 src/clean_data.py --input data/GradRates.xlsx --output data/grad_rates_clean.csv
python3 src/generate_sql.py --input data/GradRates.xlsx --output sql/grad_rates.sql

# Launch the analysis notebook
jupyter lab notebooks/analysis.ipynb
```

Then run all cells. The notebook reads `data/grad_rates_clean.csv` and writes its figures to `figures/`, using paths relative to the repository.

To run it without opening Jupyter:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/analysis.ipynb
```

To check that the key numbers quoted in this README and in `docs/methodology.md` match models refitted from the raw data:

```bash
python scripts/verify_results.py
```

---

## 🧱 SQL Layer

The `sql/` directory provides two files for database-oriented exploration:

- **`grad_rates.sql`** — Creates the `grad_rates` table and seeds all 47 records
- **`analysis_queries.sql`** — Ready-to-run analytical queries (sector averages, top performers, SAT bands, imputation sensitivity)

Tested on SQLite. To run every query against an in-memory database:

```bash
cat sql/grad_rates.sql sql/analysis_queries.sql | sqlite3 -bail :memory:
```

---

## 🔭 Future Work

- **Scale to 500+ institutions** using the [IPEDS API](https://nces.ed.gov/ipeds/) for nationally representative analysis
- **Expand feature set** — endowment per student, student-to-faculty ratio, admission rate, Pell grant percentage
- **Compare across years** — longitudinal analysis to detect trends (2010–2023)
- **Prediction API** — refit on current-scale SAT data, then wrap the model in a lightweight FastAPI endpoint
- **Classification framing** — predict whether a college exceeds the national median graduation rate

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👤 Author

**Tony Le** — Data Science, Truman State University  
[GitHub](https://github.com/DungLe-304) · [LinkedIn](https://www.linkedin.com/in/dung-le-data304/)
