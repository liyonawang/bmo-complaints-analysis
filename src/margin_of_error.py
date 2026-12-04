"""Step 3: how much could each bank's money-access share move by chance? (95% margin of error)"""
import math

import pandas as pd

from config import TABLES_DIR


def margin_points(pct, n):
    """95% margin of error, in percentage points, for a share pct (0-100) out of n complaints."""
    p = pct / 100
    return round(196 * math.sqrt(p * (1 - p) / n), 1)


def make_table():
    df = pd.read_csv(TABLES_DIR / "q3b_peer_money_access.csv")
    df["margin_points"] = [margin_points(p, n) for p, n in zip(df["pct_money_access"], df["checking_savings"])]
    df["low"] = (df["pct_money_access"] - df["margin_points"]).round(1)
    df["high"] = (df["pct_money_access"] + df["margin_points"]).round(1)
    out = df[["bank", "checking_savings", "pct_money_access", "margin_points", "low", "high"]]
    out.to_csv(TABLES_DIR / "margin_of_error.csv", index=False)
    print("  margin_of_error.csv")


if __name__ == "__main__":
    make_table()
