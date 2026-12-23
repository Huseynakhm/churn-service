"""Synthetic customer outflow data: one month = one parquet file."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

NUMERIC = ["tenure_months", "monthly_fee", "support_calls", "usage_gb"]
CATEGORICAL = ["plan", "payment_method"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "churned"


def make_month(month: str, n: int = 5000, drift: float = 0.0) -> pd.DataFrame:
    """drift=0 - world resembles training data, drift=1 - world has changed a lot from training data"""

    rng = np.random.default_rng(int(month.replace("-", "")))
    df = pd.DataFrame(
        {
            "customer_id": [f"{month}-{i:05d}" for i in range(n)],
            "month": month,
            "tenure_months": rng.integers(0, 72, n),
            "monthly_fee": rng.normal(600 + 250 * drift, 150, n).clip(180).round(2),
            "support_calls": rng.poisson(1.2 + 1.5 * drift, n),
            "usage_gb": rng.gamma(4, 6, n).round(2),
            "plan": rng.choice(["basic", "standard", "premium"], n, p=[0.5, 0.3, 0.2]),
            "payment_method": rng.choice(["card", "invoice", "wallet"], n, p=[0.6, 0.25, 0.15]),
        }
    )

    logit = (
        -1.0
        - 0.05 * df["tenure_months"]
        + 0.004 * (df["monthly_fee"] - 600)
        + 0.6 * df["support_calls"]
        - 0.02 * df["usage_gb"]
        + df["plan"].map({"basic": 0.4, "standard": 0.0, "premium": -0.6 + 2.0 * drift})
    )
    df[TARGET] = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    return df


def load_months(folder: Path) -> pd.DataFrame:
    files = sorted(Path(folder).glob("*.parquet"))
    if not files:
        raise FileNotFoundError(f"B {folder} no parquet files found")
    return pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--months", nargs="+", required=True, help="for instance 2026-07 2024-03")
    p.add_argument("--out", type=Path, default=Path("data/raw"))
    p.add_argument("--drift", type=float, default=0.8)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    for month in a.months:
        df = make_month(month, drift=a.drift)
        df.to_parquet(a.out / f"{month}.parquet", index=False)
        print(f"{month}: {len(df)} lines, mean of target: {df[TARGET].mean():.3f}")


if __name__ == "__main__":
    main()
