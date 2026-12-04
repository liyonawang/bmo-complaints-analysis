"""Settings shared by every step: file locations, banks, and the "money access" grouping."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
DB_PATH = ROOT / "data" / "complaints.db"
SQL_DIR = ROOT / "sql"
TABLES_DIR = ROOT / "outputs" / "tables"
CHARTS_DIR = ROOT / "outputs" / "charts"

# Company name exactly as it appears in the CFPB data -> short name for charts
BANKS = {
    "BMO BANK NATIONAL ASSOCIATION": "BMO",
    "TD BANK US HOLDING COMPANY": "TD",
    "PNC Bank N.A.": "PNC",
    "HUNTINGTON NATIONAL BANK, THE": "Huntington",
    "FIFTH THIRD FINANCIAL CORPORATION": "Fifth Third",
    "M&T BANK CORPORATION": "M&T",
}

# Our own grouping: sub-issues where the customer could not get their money when or how they expected
MONEY_ACCESS_SUBISSUES = [
    "Deposits and withdrawals",
    "Funds not received from closed account",
    "Funds not handled or disbursed as instructed",
    "Cashing a check",
]

# The long free-text story column is not used in this analysis, so we skip it to save memory
DROP_COLUMNS = ["consumer_complaint_narrative"]
