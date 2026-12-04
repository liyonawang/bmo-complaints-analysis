"""Run the whole project: build the database, run the SQL, check the margin of error, make the charts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import build_database
import make_charts
import margin_of_error
import run_queries

if __name__ == "__main__":
    print("Step 1/4: building database")
    build_database.build()
    print("Step 2/4: running SQL queries")
    run_queries.run_all()
    print("Step 3/4: margin of error")
    margin_of_error.make_table()
    print("Step 4/4: making charts")
    make_charts.make_all()
    print("Done. Results are in outputs/tables and outputs/charts.")
