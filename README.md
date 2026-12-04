# BMO Customer Complaints: Where to Fix First

**Short answer:** BMO's US checking/savings customers complain about **getting access to their money** far more often than customers of similar banks: **47.1%** of complaints vs a **31.2%** peer median. The biggest single problem is deposits and withdrawals.

**Tools:** SQL (SQLite) · Python (pandas, matplotlib) · Power BI

![Power BI dashboard](outputs/charts/dashboard.png)

*Power BI dashboard (`bmo_complaints_dashboard.pbix`). The bank buttons filter the three bank-comparison charts; the sub-issue chart is BMO only.*

## Business question

> Where are BMO's US customers most unhappy, compared with similar banks, and what should BMO fix first?

I compared **BMO Bank N.A.** (BMO's US bank) with five US peer banks (TD (US), PNC, Huntington, Fifth Third, M&T), using **2,579,910** complaints sent to the US Consumer Financial Protection Bureau (CFPB) from May to August 2026.

## Key findings

**1. BMO stands out on money access.**
47.1% of BMO's checking/savings complaints are about customers not getting their money when or how they expected. The five peers range from 28.5% to 36.6% (median 31.2%).

![Money access vs peers](outputs/charts/3_peer_money_access.png)

**2. The gap is bigger than chance.**
BMO has 289 checking/savings complaints, so its 47.1% has a 95% margin of error of about ±5.8 points (41.3% to 52.9%). Even the low end is above the high end of every peer's range (highest: Huntington, 40.7%). See `outputs/tables/margin_of_error.csv`.

**3. Deposits and withdrawals is the biggest single problem.**
It makes up 28.0% of BMO's checking/savings complaints, the highest of the six banks (peers: 17.7% to 23.4%).

![BMO checking problems](outputs/charts/2_bmo_checking_subissues.png)

**4. Complaint handling is not the problem.**
All six banks answered 100% of closed complaints on time. 31.3% of BMO's closed complaints (all products) ended with money back or a fix, 2nd of the six banks (range 9.9% to 43.3%).

**Context:** 61.9% of BMO complaints are about checking/savings accounts. That is similar to Huntington (65.2%) and PNC (60.1%), and higher than Fifth Third, M&T and TD (27.2% to 36.7%).

## Recommendation

Reduce money-access failures in BMO checking accounts **before** customers need to complain, starting with deposits and withdrawals. The data shows *where* the problem is, not *why*, so the next step is to read the 43 money-access complaints that include a written story (out of 136) and compare them with internal process data. Track the money-access share monthly, with the peer median (~31%) as the benchmark.

Full version: [docs/recommendation.md](docs/recommendation.md)

## Limitations

- **Not adjusted for bank size.** I compare percentages within each bank, not raw counts.
- **Small sample for BMO:** 467 complaints in total, 289 in checking/savings. Monthly numbers (65 to 76 BMO checking/savings complaints a month) are noisy: BMO's monthly money-access share ranged from 35.5% to 55.6%, and in June it was below Huntington's.
- **"Money access" is my own grouping** of four CFPB sub-issues: *Deposits and withdrawals*, *Funds not received from closed account*, *Funds not handled or disbursed as instructed*, *Cashing a check*. It is defined in [src/config.py](src/config.py) and applied the same way to every bank.
- **Complaints show what customers report, not why it happened.** Root causes need internal data or the complaint narratives (not analyzed here).
- Complaints still "in progress" are left out of the response analysis.

## Data

- Source: [CFPB Consumer Complaint Database Narratives Archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/), monthly exports for May to August 2026
- Raw files are not included (about 200 MB each). See [data/raw/README.md](data/raw/README.md) to download them.

## How to run it

```bash
pip install -r requirements.txt
# put the four CFPB CSV files in data/raw/
python run_all.py
```

This builds the SQLite database, runs every query in `sql/`, saves the results to `outputs/tables/`, works out the margin of error and draws the charts in `outputs/charts/`. The Power BI dashboard reads the CSVs in `outputs/tables/`.

## Project structure

```
bmo_complaints_dashboard.pbix   Power BI dashboard (open with Power BI Desktop, free, Windows)
run_all.py        runs the whole pipeline
sql/              one query per business question (q1 to q6)
src/              settings, database build, query runner, margin of error, charts
outputs/tables/   query results as CSV (used by Power BI)
outputs/charts/   charts and dashboard screenshot used in this README
docs/             full recommendation
```

---

Independent student project by Liyona Wang. Not affiliated with or endorsed by BMO. Built with help from Claude (AI) for code and writing.
