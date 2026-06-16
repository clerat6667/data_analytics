"""
NGO Campaign Performance Dashboard — Analysis & Visualization
Uses Pandas for analysis and Matplotlib/Seaborn for dashboard charts.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "ngo_campaign_data.csv" #csv file from online source you can replace with your own data source 
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Styling
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"figure.figsize": (12, 6), "font.size": 10})


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    df["ROI"] = ((df["Funds Raised"] - df["Campaign Cost"]) / df["Campaign Cost"] * 100).round(1)
    return df


def print_analysis(df: pd.DataFrame) -> None:
    """Run and print key analyses."""
    print("=" * 60)
    print("NGO CAMPAIGN PERFORMANCE ANALYSIS")
    print("=" * 60)

    # 1. Most successful campaign (by total funds raised)
    campaign_totals = (
        df.groupby("Campaign Name")
        .agg(
            Total_Funds=("Funds Raised", "sum"),
            Total_Volunteers=("Volunteers Joined", "sum"),
            Total_Beneficiaries=("Number of Beneficiaries", "sum"),
            Avg_Reach=("Social Media Reach", "mean"),
            Total_Cost=("Campaign Cost", "sum"),
        )
        .assign(ROI=lambda x: ((x["Total_Funds"] - x["Total_Cost"]) / x["Total_Cost"] * 100).round(1))
        .sort_values("Total_Funds", ascending=False)
    )

    best = campaign_totals.index[0]
    print(f"\n1. MOST SUCCESSFUL CAMPAIGN: {best}")
    print(f"   Total Funds Raised: ${campaign_totals.loc[best, 'Total_Funds']:,.0f}")
    print(f"   ROI: {campaign_totals.loc[best, 'ROI']}%")
    print(f"   Beneficiaries Reached: {campaign_totals.loc[best, 'Total_Beneficiaries']:,.0f}")

    print("\n   Campaign Rankings (by funds raised):")
    for i, (name, row) in enumerate(campaign_totals.iterrows(), 1):
        print(f"   {i}. {name}: ${row['Total_Funds']:,.0f}")

    # 2. Monthly donation trends
    monthly = df.groupby("Month")["Funds Raised"].sum()
    print("\n2. MONTHLY DONATION TRENDS")
    for month, amount in monthly.items():
        print(f"   {month}: ${amount:,.0f}")
    growth = (monthly.iloc[-1] - monthly.iloc[0]) / monthly.iloc[0] * 100
    print(f"   Overall growth (Jan to Jun): {growth:+.1f}%")

    # 3. Volunteer growth
    monthly_vol = df.groupby("Month")["Volunteers Joined"].sum()
    print("\n3. VOLUNTEER GROWTH")
    for month, count in monthly_vol.items():
        print(f"   {month}: {count:,} volunteers")
    vol_growth = (monthly_vol.iloc[-1] - monthly_vol.iloc[0]) / monthly_vol.iloc[0] * 100
    print(f"   Overall growth (Jan to Jun): {vol_growth:+.1f}%")

    # 4. Donation sources
    source_totals = df.groupby("Donation Source")["Funds Raised"].sum().sort_values(ascending=False)
    print("\n4. DONATION SOURCES")
    total_funds = source_totals.sum()
    for source, amount in source_totals.items():
        pct = amount / total_funds * 100
        print(f"   {source}: ${amount:,.0f} ({pct:.1f}%)")

    # 5. Cost vs Funds Raised
    cost_analysis = campaign_totals[["Total_Funds", "Total_Cost", "ROI"]]
    print("\n5. COST vs FUNDS RAISED")
    for name, row in cost_analysis.iterrows():
        print(
            f"   {name}: Cost ${row['Total_Cost']:,.0f} | "
            f"Raised ${row['Total_Funds']:,.0f} | ROI {row['ROI']}%"
        )

    return campaign_totals, monthly, monthly_vol, source_totals


def create_dashboard(df: pd.DataFrame, campaign_totals, monthly, monthly_vol, source_totals) -> None:
    """Generate dashboard visualization panels."""
    fig = plt.figure(figsize=(18, 14))
    fig.suptitle("NGO Campaign Performance Dashboard", fontsize=18, fontweight="bold", y=0.98)

    # --- 1. Donation Trends (line chart) ---
    ax1 = fig.add_subplot(2, 3, 1)
    monthly.plot(kind="line", marker="o", color="#2E86AB", linewidth=2, ax=ax1)
    ax1.set_title("Monthly Donation Trends", fontweight="bold")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Funds Raised ($)")
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax1.tick_params(axis="x", rotation=45)

    # --- 2. Campaign Comparison (bar chart) ---
    ax2 = fig.add_subplot(2, 3, 2)
    campaign_totals["Total_Funds"].plot(
        kind="barh", color=sns.color_palette("muted", len(campaign_totals)), ax=ax2
    )
    ax2.set_title("Campaign Comparison — Total Funds Raised", fontweight="bold")
    ax2.set_xlabel("Total Funds ($)")
    ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    # --- 3. Volunteer Statistics (grouped bar) ---
    ax3 = fig.add_subplot(2, 3, 3)
    vol_by_campaign = df.groupby("Campaign Name")["Volunteers Joined"].sum().sort_values(ascending=True)
    vol_by_campaign.plot(kind="barh", color="#A23B72", ax=ax3)
    ax3.set_title("Volunteer Statistics by Campaign", fontweight="bold")
    ax3.set_xlabel("Total Volunteers Joined")

    # --- 4. Geographic Distribution (funds by region) ---
    ax4 = fig.add_subplot(2, 3, 4)
    region_funds = df.groupby("Region")["Funds Raised"].sum().sort_values(ascending=False)
    colors = sns.color_palette("Set2", len(region_funds))
    wedges, texts, autotexts = ax4.pie(
        region_funds,
        labels=region_funds.index,
        autopct="%1.1f%%",
        colors=colors,
        startangle=90,
        pctdistance=0.75,
    )
    ax4.set_title("Geographic Distribution — Funds by Region", fontweight="bold")

    # --- 5. Donation Sources (donut) ---
    ax5 = fig.add_subplot(2, 3, 5)
    source_colors = sns.color_palette("pastel", len(source_totals))
    wedges, texts, autotexts = ax5.pie(
        source_totals,
        labels=source_totals.index,
        autopct="%1.1f%%",
        colors=source_colors,
        startangle=90,
        pctdistance=0.75,
        wedgeprops=dict(width=0.45),
    )
    ax5.set_title("Donation Sources", fontweight="bold")

    # --- 6. Cost vs Funds Raised (scatter) ---
    ax6 = fig.add_subplot(2, 3, 6)
    scatter_data = campaign_totals.reset_index()
    sns.scatterplot(
        data=scatter_data,
        x="Total_Cost",
        y="Total_Funds",
        hue="Campaign Name",
        s=150,
        ax=ax6,
        legend=False,
    )
    max_val = max(scatter_data["Total_Cost"].max(), scatter_data["Total_Funds"].max())
    ax6.plot([0, max_val], [0, max_val], "--", color="gray", alpha=0.5, label="Break-even")
    for _, row in scatter_data.iterrows():
        ax6.annotate(
            row["Campaign Name"].split()[0],
            (row["Total_Cost"], row["Total_Funds"]),
            fontsize=8,
            ha="center",
        )
    ax6.set_title("Cost vs Funds Raised", fontweight="bold")
    ax6.set_xlabel("Total Campaign Cost ($)")
    ax6.set_ylabel("Total Funds Raised ($)")
    ax6.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax6.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    dashboard_path = OUTPUT_DIR / "ngo_campaign_dashboard.png"
    plt.savefig(dashboard_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"\nDashboard saved: {dashboard_path}")

    # Individual charts for Power BI / reports
    _save_individual_charts(df, campaign_totals, monthly, monthly_vol, source_totals)


def _save_individual_charts(df, campaign_totals, monthly, monthly_vol, source_totals) -> None:
    charts_dir = OUTPUT_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5))
    monthly.plot(kind="area", color="#2E86AB", alpha=0.3, ax=ax)
    monthly.plot(kind="line", marker="o", color="#2E86AB", linewidth=2, ax=ax)
    ax.set_title("Donation Trends Over Time")
    ax.set_ylabel("Funds Raised ($)")
    fig.savefig(charts_dir / "01_donation_trends.png", dpi=120, bbox_inches="tight")
    plt.close()

    fig, ax = plt.subplots(figsize=(10, 6))
    monthly_vol.plot(kind="bar", color="#A23B72", ax=ax)
    ax.set_title("Monthly Volunteer Growth")
    ax.set_ylabel("Volunteers Joined")
    ax.tick_params(axis="x", rotation=45)
    fig.savefig(charts_dir / "02_volunteer_growth.png", dpi=120, bbox_inches="tight")
    plt.close()

    print(f"Individual charts saved: {charts_dir}")


def export_to_excel(df: pd.DataFrame, campaign_totals, monthly, source_totals) -> None:
    """Export analysis summaries to Excel for manual review."""
    excel_path = OUTPUT_DIR / "ngo_campaign_analysis.xlsx"

    monthly_trends = monthly.reset_index()
    monthly_trends.columns = ["Month", "Total Funds Raised"]

    source_breakdown = source_totals.reset_index()
    source_breakdown.columns = ["Donation Source", "Total Funds Raised"]
    source_breakdown["Percentage"] = (
        source_breakdown["Total Funds Raised"] / source_breakdown["Total Funds Raised"].sum() * 100
    ).round(1)

    region_summary = (
        df.groupby("Region")
        .agg(
            Funds_Raised=("Funds Raised", "sum"),
            Volunteers=("Volunteers Joined", "sum"),
            Beneficiaries=("Number of Beneficiaries", "sum"),
            Campaign_Cost=("Campaign Cost", "sum"),
        )
        .reset_index()
    )

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Raw Data", index=False)
        campaign_totals.reset_index().to_excel(writer, sheet_name="Campaign Summary", index=False)
        monthly_trends.to_excel(writer, sheet_name="Monthly Trends", index=False)
        source_breakdown.to_excel(writer, sheet_name="Donation Sources", index=False)
        region_summary.to_excel(writer, sheet_name="Geographic Summary", index=False)

    print(f"Excel report saved: {excel_path}")


def main() -> None:
    df = load_data()
    campaign_totals, monthly, monthly_vol, source_totals = print_analysis(df)
    create_dashboard(df, campaign_totals, monthly, monthly_vol, source_totals)
    export_to_excel(df, campaign_totals, monthly, source_totals)
    print("\nAnalysis complete.")


if __name__ == "__main__":
    main()
