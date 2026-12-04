"""Step 2: run every .sql file in sql/ and save each result as a CSV in outputs/tables."""
import sqlite3

import pandas as pd

from config import BANKS, DB_PATH, SQL_DIR, TABLES_DIR


def add_short_bank_name(df):
    """Add a 'bank' column (e.g. 'BMO') next to the long CFPB company name."""
    if "company" not in df.columns:
        return df
    df.insert(1, "bank", df["company"].map(BANKS))
    return df


def run_one(con, sql_path):
    df = pd.read_sql(sql_path.read_text(), con)
    df = add_short_bank_name(df)
    out_path = TABLES_DIR / f"{sql_path.stem}.csv"
    df.to_csv(out_path, index=False)
    print(f"  {sql_path.name} -> {out_path.name} ({len(df)} rows)")


def run_all():
    if not DB_PATH.exists():
        raise SystemExit("Database not found. Run build_database.py first.")
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    for sql_path in sorted(SQL_DIR.glob("*.sql")):
        run_one(con, sql_path)
    con.close()


if __name__ == "__main__":
    run_all()
