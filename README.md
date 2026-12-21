# Graduation Rates vs. SAT Scores — Public vs. Private Colleges

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)
![SQL](https://img.shields.io/badge/SQL-SQLite%20%7C%20PostgreSQL-lightgrey?logo=postgresql)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

An end-to-end statistical analysis pipeline examining the relationship between SAT scores and graduation rates across 47 U.S. colleges, segmented by institutional sector (public vs. private). The project covers data cleaning, exploratory analysis, OLS regression modeling, ANCOVA-style interaction testing, and SQL-based data exploration.

---

## 🎯 Research Question

> **Does the relationship between SAT scores and graduation rates differ significantly between public and private institutions?**

---

## 🔑 Key Findings

### Correlation (SAT Total vs. Graduation Rate)

| Sector | r | p-value | Interpretation |
|--------|---|---------|----------------|
| Public | 0.701 | 0.0006 | Strong, highly significant |
| Private | 0.572 | 0.0018 | Moderate, significant |

Both sectors show a statistically significant positive correlation, but the relationship is stronger among public institutions.

### OLS Regression Models

| Sector | Intercept | Slope (per SAT point) |
|--------|-----------|-----------------------|
| Public | −51.39 | +0.1040 |
| Private | +8.94 | +0.0617 |

Public colleges show a steeper slope: each additional SAT point associates with a larger gain in graduation rate compared to private colleges.

### Interaction Test (ANCOVA-style)

Model: `graduation_rate ~ sat_total * sector`

The interaction term (slope difference between sectors) yielded **p = 0.175**, indicating the difference in slopes is **not statistically significant** at α = 0.05. While descriptive differences exist, we cannot reject the null hypothesis of equal slopes.

---

## 📦 Data

| File | Description |
|------|-------------|
| `data/GradRates.xlsx` | Raw dataset (47 colleges) |
| `data/grad_rates_clean.csv` | Cleaned, analysis-ready CSV |
| `sql/grad_rates.sql` | SQL seed file (`grad_rates` table + INSERTs) |

**Schema:**

| Column | Type | Description |
|--------|------|-------------|
| `sector` | TEXT | `Public` or `Private` |
| `graduation_rate` | REAL | 6-year graduation rate (%) |
| `sat_total` | INTEGER | SAT Math + Verbal combined score |
| `sat_imputed` | INTEGER | `1` = SAT was imputed from the average ACT score in the source |

> **Note on imputation:** 9 colleges (7 public, 2 private) have SAT scores imputed from ACT. The imputation comes from the original data source, which marks these rows with `*` and the note "*imputed from average ACT score". It does not say how the conversion was done. A sensitivity analysis excluding all 9 (n = 38) is included in the notebook and yields consistent results.

### ⚠️ Data Limitations

- **Old data, old SAT scale.** The data are from the mid-1990s and use the SAT scale in place before the 1995 recentering. These scores are **not comparable with current SAT scores**, so the models must not be used to predict graduation rates from a current score.
- **Undated source.** The spreadsheet itself does not state a year.
- **Small, observational sample.** 47 colleges, with no controls beyond SAT and sector. The results are associations, not causal effects.

---

## 📊 Figures

**Scatter plot with sector-specific regression fits:**

![Scatter with regression fits](figures/scatter_with_fits.png)

---

## 🗂️ Repository Structure

```
graduation-rates-sat-analysis/
├── data/
│   ├── GradRates.xlsx          # Raw data
│   └── grad_rates_clean.csv    # Cleaned data
├── docs/
│   └── methodology.md          # Analysis methodology & write-up
├── figures/
│   ├── scatter_with_fits.png   # Main visualization
│   └── diagnostics.png         # Visualization
├── notebooks/
│   └── analysis.ipynb          # Full reproducible analysis
├── sql/
│   ├── grad_rates.sql          # Seed file (schema + data)
│   └── analysis_queries.sql    # Analytical SQL queries
├── src/
│   └── generate_sql.py         # Script: Excel → SQL seed
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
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

# (Optional) Regenerate the SQL seed file from source data
python3 src/generate_sql.py --input data/GradRates.xlsx --output sql/grad_rates.sql

# Launch the analysis notebook
jupyter lab notebooks/analysis.ipynb
```

Then run all cells. The notebook reads `data/grad_rates_clean.csv` and writes its figures to `figures/`, using paths relative to the repository.

To run it without opening Jupyter:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/analysis.ipynb
```

---

## 🧱 SQL Layer

The `sql/` directory provides two files for database-oriented exploration:

- **`grad_rates.sql`** — Creates the `grad_rates` table and seeds all 47 records
- **`analysis_queries.sql`** — Ready-to-run analytical queries (sector averages, top performers, SAT bands, imputation sensitivity)

Compatible with SQLite, PostgreSQL, and MySQL.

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
