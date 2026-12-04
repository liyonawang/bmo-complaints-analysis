"""Step 3: turn the CSV tables into PNG charts for the README (BMO highlighted, peers in gray)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from config import CHARTS_DIR, MONEY_ACCESS_SUBISSUES, TABLES_DIR

BMO_COLOR = "#0079C1"
PEER_COLOR = "#B0B7BF"


def read_table(name):
    return pd.read_csv(TABLES_DIR / f"{name}.csv")


def tidy(ax):
    """Remove the top and right borders so the chart looks cleaner."""
    ax.spines[["top", "right"]].set_visible(False)


def save(fig, name):
    for ax in fig.axes:
        tidy(ax)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / f"{name}.png", dpi=150)
    plt.close(fig)
    print(f"  {name}.png")


def bank_colors(banks):
    return [BMO_COLOR if b == "BMO" else PEER_COLOR for b in banks]


def chart_bmo_products():
    df = read_table("q1a_bmo_products").iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(df["product"].str.slice(0, 45), df["pct"], color=BMO_COLOR)
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_xlabel("% of BMO complaints")
    ax.set_title("BMO complaints by product (May–Aug 2026)")
    save(fig, "1_bmo_products")


def chart_bmo_subissues():
    df = read_table("q2_bmo_checking_subissues").iloc[::-1]
    colors = [BMO_COLOR if s in MONEY_ACCESS_SUBISSUES else PEER_COLOR for s in df["sub_issue"]]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.barh(df["sub_issue"].str.slice(0, 45), df["pct"], color=colors)
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_xlabel("% of BMO checking/savings complaints")
    ax.set_title("BMO checking/savings problems (blue = money access)")
    save(fig, "2_bmo_checking_subissues")


def chart_peer_money_access():
    df = read_table("q3b_peer_money_access")
    peer_median = df.loc[df["bank"] != "BMO", "pct_money_access"].median()
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(df["bank"], df["pct_money_access"], color=bank_colors(df["bank"]))
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.hlines(peer_median, -0.6, len(df) - 0.5, color="black", linestyle="--", linewidth=1)
    ax.set_xlim(-0.6, len(df) + 0.9)
    ax.text(len(df) - 0.4, peer_median, f"Peer median\n{peer_median:.1f}%", va="center")
    ax.set_ylabel("% of checking/savings complaints")
    ax.set_title("Money-access complaints: BMO vs peers (May–Aug 2026)")
    save(fig, "3_peer_money_access")


def chart_peer_relief():
    df = read_table("q4_peer_response")
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(df["bank"], df["pct_any_relief"], color=bank_colors(df["bank"]))
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_ylabel("% of closed complaints")
    ax.set_title("Complaints closed with relief (money back or a fix)")
    save(fig, "4_peer_relief")


def label_line_ends(ax, df):
    """Write "BMO" and "5 peer banks" at the right end of the lines instead of a legend."""
    last = df[df["month"] == df["month"].max()]
    bmo_y = last.loc[last["bank"] == "BMO", "pct_money_access"].iloc[0]
    peer_y = last.loc[last["bank"] != "BMO", "pct_money_access"].median()
    month = last["month"].iloc[0]
    ax.annotate("BMO", (month, bmo_y), xytext=(6, 0), textcoords="offset points",
                va="center", fontsize=9, color=BMO_COLOR, weight="bold")
    ax.annotate("5 peer banks", (month, peer_y), xytext=(8, 0), textcoords="offset points",
                va="center", fontsize=9, color="#6B7280")


def chart_monthly():
    df = read_table("q5_monthly_money_access")
    fig, ax = plt.subplots(figsize=(7, 4))
    for bank, rows in df.groupby("bank"):
        is_bmo = bank == "BMO"
        ax.plot(rows["month"], rows["pct_money_access"], marker="o", label=bank,
                color=BMO_COLOR if is_bmo else PEER_COLOR, linewidth=2.5 if is_bmo else 1)
    ax.set_ylabel("% money-access complaints")
    ax.set_title("Money-access share by month")
    label_line_ends(ax, df)
    save(fig, "5_monthly_money_access")


def make_all():
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    chart_bmo_products()
    chart_bmo_subissues()
    chart_peer_money_access()
    chart_peer_relief()
    chart_monthly()


if __name__ == "__main__":
    make_all()
