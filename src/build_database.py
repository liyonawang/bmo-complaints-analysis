"""Step 1: load the CFPB CSV exports from data/raw into one SQLite database."""
import sqlite3

import pandas as pd

from config import BANKS, DB_PATH, DROP_COLUMNS, MONEY_ACCESS_SUBISSUES, RAW_DIR


def clean_column_name(name):
    """'Timely response?' -> 'timely_response'"""
    return name.lower().replace("?", "").replace("-", "_").replace(" ", "_")


def load_csv(con, path):
    """Append one CSV to the complaints table, 200,000 rows at a time."""
    for chunk in pd.read_csv(path, dtype=str, chunksize=200_000):
        chunk.columns = [clean_column_name(c) for c in chunk.columns]
        # keep a 1/0 flag for "has a written story" before dropping the long text
        chunk["has_narrative"] = chunk["consumer_complaint_narrative"].notna().astype(int)
        chunk = chunk.drop(columns=DROP_COLUMNS, errors="ignore")
        chunk.to_sql("complaints", con, if_exists="append", index=False)


def save_lookup_tables(con):
    """Store the bank list and the money-access grouping so the SQL files can use them."""
    banks = pd.DataFrame({"company": list(BANKS), "bank": list(BANKS.values())})
    banks.to_sql("banks", con, if_exists="replace", index=False)
    groups = pd.DataFrame({"sub_issue": MONEY_ACCESS_SUBISSUES})
    groups.to_sql("money_access_subissues", con, if_exists="replace", index=False)


def build():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise SystemExit(f"No CSV files found in {RAW_DIR}. See data/raw/README.md.")

    con = sqlite3.connect(DB_PATH)
    con.execute("DROP TABLE IF EXISTS complaints")
    for path in csv_files:
        print(f"  loading {path.name}")
        load_csv(con, path)

    con.execute("CREATE INDEX idx_company ON complaints(company)")
    save_lookup_tables(con)
    con.commit()

    total, dupes = con.execute(
        "SELECT COUNT(*), COUNT(*) - COUNT(DISTINCT complaint_id) FROM complaints"
    ).fetchone()
    con.close()
    print(f"  {total:,} complaints loaded, {dupes} duplicate IDs")


if __name__ == "__main__":
    build()
