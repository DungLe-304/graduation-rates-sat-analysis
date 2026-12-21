"""Check the key numbers quoted in the docs against freshly fitted models.

The models are fitted from data/GradRates.xlsx. The quoted numbers are read from
README.md and docs/methodology.md, so changing either the data or the text makes
the check fail when they no longer agree.

Tolerance: a quoted number may differ from the computed one by at most half a
unit in its last quoted decimal (0.175 allows 0.0005). "< 0.001" must hold as
written. Every place that matches a pattern is checked.

Usage: python scripts/verify_results.py
Exit code: 0 if everything matches, 1 otherwise.
"""

import re
import sys
from pathlib import Path

import statsmodels.formula.api as smf
from scipy import stats

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from clean_data import load_clean  # noqa: E402

NUM = r"([+\-−]?\d+(?:\.\d+)?)"
P = r"((?:< )?\d+\.\d+)"
WORDS = {"nine": "9"}


def fit(df):
    """Return the quoted quantities for one sample."""
    additive = smf.ols("graduation_rate ~ sat_total + sector", data=df).fit()
    interaction = smf.ols("graduation_rate ~ sat_total * sector", data=df).fit()
    public = df[df["sector"] == "Public"]
    private = df[df["sector"] == "Private"]
    r_pub, p_pub = stats.pearsonr(public["sat_total"], public["graduation_rate"])
    r_pri, p_pri = stats.pearsonr(private["sat_total"], private["graduation_rate"])
    return {
        "n": len(df),
        "n_pub": len(public),
        "n_pri": len(private),
        "gap": additive.params["sector[T.Public]"],
        "gap_p": additive.pvalues["sector[T.Public]"],
        "inter": interaction.params["sat_total:sector[T.Public]"],
        "inter_p": interaction.pvalues["sat_total:sector[T.Public]"],
        "r_pub": r_pub,
        "p_pub": p_pub,
        "r_pri": r_pri,
        "p_pri": p_pri,
    }


def build_checks(full, obs, imputed):
    """List (file, label, pattern, computed values), one value per group."""
    readme, method = "README.md", "docs/methodology.md"
    n_imp, n_imp_pub, n_imp_pri = imputed
    checks = []
    for doc in (readme, method):
        checks += [
            (doc, "additive gap in the headline (n = 47)",
             rf"graduate about {NUM} percentage points fewer students than private "
             rf"colleges \((?:additive model, )?p {P}\)",
             [-full["gap"], full["gap_p"]]),
            (doc, "interaction p-value in the text",
             rf"(?:not statistically significant\*{{0,2}}|interaction) \((?:interaction )?p = {P}",
             [full["inter_p"]]),
            (doc, "imputed schools by sector",
             r"(\d+|nine) (?:colleges|institutions) \((\d+) public, (\d+) private\) have SAT scores imputed",
             [n_imp, n_imp_pub, n_imp_pri]),
        ]
    checks += [
        (readme, "sample size of the additive model", r"sat_total \+ sector` \(n = (\d+)", [full["n"]]),
        (readme, "additive model table",
         rf"\| Public \(vs\. private\) \| {NUM} pp \|[^|]*\| {P} \|",
         [full["gap"], full["gap_p"]]),
        (readme, "additive gap without imputed SAT (n = 38)",
         rf"Without the (\d+) schools whose SAT was imputed \(n = (\d+)\), the gap is {NUM} pp \(p = {P}\)",
         [n_imp, obs["n"], obs["gap"], obs["gap_p"]]),
        (readme, "imputation note", r"excluding all (\d+) \(n = (\d+)\)", [n_imp, obs["n"]]),
        (readme, "public correlation", rf"\| Public \| (\d+) \| {NUM} \| {P} \|",
         [full["n_pub"], full["r_pub"], full["p_pub"]]),
        (readme, "private correlation", rf"\| Private \| (\d+) \| {NUM} \| {P} \|",
         [full["n_pri"], full["r_pri"], full["p_pri"]]),
        (method, "additive model table", rf"\| `sector\[Public\]` \| {NUM} \|[^|]*\| {P} \|",
         [full["gap"], full["gap_p"]]),
        (method, "sample size of the additive model", r"R² = [\d.]+, n = (\d+)\.", [full["n"]]),
        (method, "public correlation", rf"\| Public \| {NUM} \| {P} \|", [full["r_pub"], full["p_pub"]]),
        (method, "private correlation", rf"\| Private \| {NUM} \| {P} \|", [full["r_pri"], full["p_pri"]]),
        (method, "interaction table", rf"\| `sat_total:sector\[Public\]` \| {NUM} \| {P} \|",
         [full["inter"], full["inter_p"]]),
        (method, "influence table, no school left out",
         rf"\| None \| {NUM} \({P}\) \| {NUM} \| {P} \|",
         [full["r_pub"], full["p_pub"], full["gap"], full["inter_p"]]),
        (method, "sensitivity sample",
         r"Excluding all (\d+|nine) imputed records \(n = (\d+): (\d+) public, (\d+) private\)",
         [n_imp, obs["n"], obs["n_pub"], obs["n_pri"]]),
        (method, "sensitivity table header",
         r"\| Full sample \(n = (\d+)\) \| Observed SAT only \(n = (\d+)\) \|", [full["n"], obs["n"]]),
        (method, "sensitivity table, public r",
         rf"\| Public: r \(p-value\) \| {NUM} \({P}\) \| {NUM} \({P}\) \|",
         [full["r_pub"], full["p_pub"], obs["r_pub"], obs["p_pub"]]),
        (method, "sensitivity table, private r",
         rf"\| Private: r \(p-value\) \| {NUM} \({P}\) \| {NUM} \({P}\) \|",
         [full["r_pri"], full["p_pri"], obs["r_pri"], obs["p_pri"]]),
        (method, "sensitivity table, additive gap",
         rf"\| Additive model: public gap \(p-value\) \| {NUM} \({P}\) \| {NUM} \({P}\) \|",
         [full["gap"], full["gap_p"], obs["gap"], obs["gap_p"]]),
        (method, "sensitivity table, interaction p-value",
         rf"\| Interaction p-value \| {P} \| {P} \|", [full["inter_p"], obs["inter_p"]]),
        (method, "conclusion, gap without imputed SAT",
         rf"when the (\d+|nine) schools with imputed SAT scores are excluded \({NUM} points, p = {P}\)",
         [n_imp, obs["gap"], obs["gap_p"]]),
    ]
    return checks


def matches(quoted, computed):
    """Compare a quoted number with the computed value at the quoted precision."""
    text = WORDS.get(quoted, quoted).replace("−", "-")
    if text.startswith("< "):
        return computed < float(text[2:])
    decimals = len(text.partition(".")[2])
    return abs(float(text) - computed) <= 0.5 * 10 ** -decimals + 1e-9


def main():
    df = load_clean(REPO_ROOT / "data" / "GradRates.xlsx")
    is_imputed = df["sat_imputed"] == 1
    sectors = df.loc[is_imputed, "sector"]
    imputed = (int(is_imputed.sum()), int((sectors == "Public").sum()), int((sectors == "Private").sum()))

    errors, count, texts = [], 0, {}
    for doc, label, pattern, computed in build_checks(fit(df), fit(df[~is_imputed]), imputed):
        if doc not in texts:
            texts[doc] = (REPO_ROOT / doc).read_text(encoding="utf-8")
        found = list(re.finditer(pattern, texts[doc]))
        if not found:
            errors.append(f"{doc}: {label}: text not found. If it was reworded, update the "
                          "pattern in scripts/verify_results.py")
        for match in found:
            line = texts[doc].count("\n", 0, match.start()) + 1
            for quoted, value in zip(match.groups(), computed):
                count += 1
                if not matches(quoted, value):
                    errors.append(f"{doc}:{line}: {label}: quoted {quoted}, computed {value:.6g}")

    if errors:
        print(f"FAILED: {len(errors)} problem(s) in the quoted results", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"OK: {count} quoted numbers match the models fitted from data/GradRates.xlsx")
    return 0


if __name__ == "__main__":
    sys.exit(main())
