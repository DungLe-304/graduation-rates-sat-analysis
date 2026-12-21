# AGENTS.md

Rules for every coding agent (Claude Code, OpenAI Codex, Google Antigravity).
Static content only: current state lives in `docs/handoff.md`.

## Overview
Statistical analysis of SAT scores and graduation rates at 47 U.S. colleges
(20 public, 27 private), using mid-1990s data. It covers data cleaning,
correlation, OLS regression, an additive model and an interaction test for
sector, and a small SQLite layer. Goals and scope: `docs/project-brief.md`.
Full statistical write-up: `docs/methodology.md`.

## Tech stack & commands
Python 3.9 to 3.13 (pandas, statsmodels, scipy, matplotlib, plotly), Jupyter, SQLite.
Run everything from the repo root.

```bash
# Install
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Regenerate the cleaned CSV from the spreadsheet
python3 src/clean_data.py --input data/GradRates.xlsx --output data/grad_rates_clean.csv

# Regenerate the SQL seed from the spreadsheet
python3 src/generate_sql.py --input data/GradRates.xlsx --output sql/grad_rates.sql

# Execute the notebook top to bottom (also rewrites figures/*.png)
jupyter nbconvert --to notebook --execute --inplace notebooks/analysis.ipynb

# Run every SQL query against an in-memory database
cat sql/grad_rates.sql sql/analysis_queries.sql | sqlite3 -bail :memory:

# Check the key numbers in the docs against refitted models
python3 scripts/verify_results.py
```

There is no unit test suite. The last five commands are the checks: all
must exit without errors, and regenerating the CSV and the seed must leave both
files unchanged.

## Directory map
| Path | Content |
|------|---------|
| `data/GradRates.xlsx` | Raw source. Never edit |
| `data/grad_rates_clean.csv` | Generated data that the notebook reads. Change the script, not this file |
| `src/clean_data.py` | Cleans the spreadsheet and writes the CSV |
| `src/generate_sql.py` | Builds the SQL seed from the spreadsheet |
| `sql/grad_rates.sql` | Generated seed. Change the script, not this file |
| `sql/analysis_queries.sql` | Analytical queries on table `grad_rates` |
| `scripts/verify_results.py` | Checks the quoted numbers. Update its patterns when rewording them |
| `.github/workflows/ci.yml` | Runs the checks, except the notebook, on Python 3.9 |
| `notebooks/analysis.ipynb` | Full analysis; writes the figures |
| `figures/` | Generated PNGs used by the README |
| `docs/` | Methodology, project brief and decisions (Obsidian vault) |
| `docs/handoff.md`, `docs/devlog/`, `docs/ideas.md` | Working notes. Local only and ignored by Git: never commit them |

## Conventions & hard constraints
- Code, comments, commit messages and `docs/` are in English.
- Commit messages use `type: summary` (`fix:`, `feat:`, `docs:`, `chore:`).
- The SQL table is named `grad_rates`. SQL is tested on SQLite only; do not
  claim support for another database without testing it.
- Dependencies are pinned. A new pin must install on both Python 3.9 and 3.13.
- Use paths relative to the repo. No machine- or Colab-specific paths.
- Numbers in `README.md` and `docs/methodology.md` must match the output of
  the executed notebook. Change them together.
- Nine schools have SAT scores imputed from ACT (`sat_imputed = 1`).
- SAT scores are on the scale used before the 1995 recentering. Never feed a
  current SAT score to these models or compare the two.
- The study is observational: describe associations, not causal effects.

## Session protocol
- Session start: read docs/handoff.md and run `git status`. Check whether the
  handoff is stale: `status: in progress`, a different branch, or commits made
  after it (the start-session skill has the commands). Then summarize the
  current state in 3 bullets before working.
- Milestones: after each finished step, and before each commit, briefly update
  docs/handoff.md in place. Set `status: in progress`, refresh the other
  frontmatter fields, then Done this session, Modified / uncommitted files (as
  they will be after the commit), and Next steps. No devlog entry yet.
- During work: when a design choice is made, add a note to docs/decisions/
  using docs/decisions/_template.md.
- Session end (when the user says "wrap up"): overwrite docs/handoff.md
  with `status: wrapped up`, describing the repo as it will be after the
  suggested commit. Write docs/devlog/YYYY-MM-DD.md from the template
  (append a new section if the file exists), and suggest a git commit message.
- Never put session state in AGENTS.md.
- Only one agent edits the repo at a time.
- Do not edit docs/personal-notes.md.
