#!/usr/bin/env python3
"""Fit three OLS models and export a paper table from synthetic snack data."""
import csv
import json
from pathlib import Path


def build_regression(demo: Path):
    try:
        import numpy as np
        import statsmodels.api as sm
    except ImportError as exc:
        raise SystemExit(
            "Install analysis dependencies with: python -m pip install -r scripts/requirements.txt"
        ) from exc

    source = demo / "data" / "snack-study.csv"
    with source.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) < 6:
        raise ValueError("The regression demo needs at least six complete observations.")
    columns = ["satisfaction", "wait_minutes", "price", "fresh"]
    values = np.array([[float(row[key]) for key in columns] for row in rows])
    if not np.isfinite(values).all():
        raise ValueError("Regression values must be finite, with no missing observations.")
    y = values[:, 0]
    specifications = [columns[1:2], columns[1:3], columns[1:4]]
    models = []
    for predictors in specifications:
        indexes = [columns.index(key) for key in predictors]
        x = sm.add_constant(values[:, indexes], has_constant="add")
        if np.linalg.matrix_rank(x) != x.shape[1]:
            raise ValueError("The model matrix is rank deficient; check the predictors.")
        result = sm.OLS(y, x).fit()
        models.append({
            "predictors": predictors,
            "n": int(result.nobs),
            "r_squared": float(result.rsquared),
            "adjusted_r_squared": float(result.rsquared_adj),
            "df_resid": int(result.df_resid),
            "terms": {
                key: {"coefficient": float(coef), "standard_error": float(se),
                      "p_value": float(p_value)}
                for key, coef, se, p_value in zip(
                    ["const"] + predictors, result.params, result.bse, result.pvalues
                )
            },
        })

    def stars(p_value):
        return "***" if p_value < .01 else "**" if p_value < .05 else "*" if p_value < .1 else ""

    lines = [
        "% Generated from snack-study.csv by scripts/build_regression.py.",
        r"\begin{tabular}{@{}lccc@{}}", r"\toprule",
        r" & (1) & (2) & (3) \\",
        r"\multicolumn{4}{c}{應變數：點心滿意度} \\", r"\midrule",
    ]
    for key, label in [("wait_minutes", "等待時間（分鐘）"), ("price", "價格（單位）"),
                       ("fresh", "現烤指標"), ("const", "常數項")]:
        coefficient_cells, se_cells = [], []
        for model in models:
            term = model["terms"].get(key)
            if term is None:
                coefficient_cells.append("---")
                se_cells.append("")
            else:
                coefficient_cells.append(
                    f"${term['coefficient']:.3f}^{{{stars(term['p_value'])}}}$"
                )
                se_cells.append(f"$({term['standard_error']:.3f})$")
        lines.extend([label + " & " + " & ".join(coefficient_cells) + r" \\",
                      " & " + " & ".join(se_cells) + r" \\"])
    lines.append(r"\midrule")
    lines.append("觀測數 & " + " & ".join(str(m["n"]) for m in models) + r" \\")
    lines.append(r"$R^2$ & " + " & ".join(f"{m['r_squared']:.3f}" for m in models) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (demo / "data" / "regression-table.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (demo / "data" / "regression-macros.tex").write_text(
        rf"\newcommand{{\RegressionN}}{{{len(rows)}}}" + "\n", encoding="utf-8"
    )
    (demo / "data" / "regression-results.json").write_text(
        json.dumps({"data_source": "snack-study.csv", "synthetic": True,
                    "standard_errors": "classical OLS; two-sided Student t tests",
                    "star_cutoffs": {"*": .1, "**": .05, "***": .01}, "models": models},
                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demo", type=Path, help="Path to a scientist or Pokémon example.")
    build_regression(parser.parse_args().demo)
