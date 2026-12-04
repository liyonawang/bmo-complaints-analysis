# Raw data (not included in the repo)

The raw files are too large for GitHub (about 200 MB each), so they are not committed.

To reproduce the analysis:

1. Go to the [CFPB Consumer Complaint Database Narratives Archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/).
2. Download these exports: **May 2026, June 2026, July 2026, August 2026**.
3. Unzip them and put the four `.csv` files in this folder. The files used in this project were named `CCDB_Export_18_May_2026.csv`, `CCDB_Export_19_June_2026.csv`, `CCDB_Export_20_July_2026.csv` and `CCDB_Export_21_August_2026.csv`.
4. From the project folder, run `python run_all.py`.
