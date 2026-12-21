"""Build the cleaned CSV from the GradRates.xlsx spreadsheet.

Usage (the paths below are the defaults):
  python src/clean_data.py
  python src/clean_data.py --input data/GradRates.xlsx --output data/grad_rates_clean.csv
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]

def load_clean(path) -> pd.DataFrame:
    """Read the spreadsheet and return one tidy row per college."""
    df = pd.read_excel(path)
    # Rows without these values are notes or blanks, not colleges
    df = df.dropna(subset=['College Name','Public (1)/ Private (2)','Graduation rate','Average SAT Math + Verbal']).copy()
    df['sector'] = np.where(df['Public (1)/ Private (2)'] == 1.0, 'Public', 'Private')
    # The source marks SAT scores imputed from ACT with '*' in an unnamed column
    df['sat_imputed'] = df['Unnamed: 5'].fillna('').astype(str).str.strip().eq('*').astype(int)
    df = df.rename(columns={'College Name':'college_name',
                            'State':'state',
                            'Graduation rate':'graduation_rate',
                            'Average SAT Math + Verbal':'sat_total'})
    return df[['college_name','state','sector','graduation_rate','sat_total','sat_imputed']]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=REPO_ROOT / "data" / "GradRates.xlsx", help="Path to GradRates.xlsx")
    ap.add_argument("--output", default=REPO_ROOT / "data" / "grad_rates_clean.csv", help="Path to write .csv file")
    args = ap.parse_args()
    load_clean(args.input).to_csv(args.output, index=False)

if __name__ == "__main__":
    main()
