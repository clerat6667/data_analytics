# Power BI Dashboard Setup Guide

## Data Source

Import `data/ngo_campaign_data.csv` or `output/ngo_campaign_analysis.xlsx` into Power BI Desktop.

Recommended: use the **Excel file** (`output/ngo_campaign_analysis.xlsx`) — it includes pre-built summary sheets.

---

## Data Model

### Fact Table: Raw Data
| Column | Type | Description |
|--------|------|-------------|
| Campaign Name | Text | Campaign identifier |
| Date | Date | Campaign activity date |
| Funds Raised | Decimal | Donations collected |
| Volunteers Joined | Whole Number | New volunteers |
| Social Media Reach | Whole Number | Impressions/reach |
| Number of Beneficiaries | Whole Number | People helped |
| Donation Source | Text | Individual / Corporate / Government |
| Campaign Cost | Decimal | Operating cost |
| Region | Text | Geographic region |

### Calculated Columns (DAX)

```dax
Month = FORMAT('Raw Data'[Date], "YYYY-MM")
ROI % = DIVIDE('Raw Data'[Funds Raised] - 'Raw Data'[Campaign Cost], 'Raw Data'[Campaign Cost]) * 100
Net Funds = 'Raw Data'[Funds Raised] - 'Raw Data'[Campaign Cost]
```

### Measures (DAX)

```dax
Total Funds Raised = SUM('Raw Data'[Funds Raised])
Total Volunteers = SUM('Raw Data'[Volunteers Joined])
Total Beneficiaries = SUM('Raw Data'[Number of Beneficiaries])
Total Campaign Cost = SUM('Raw Data'[Campaign Cost])
Average ROI = AVERAGE('Raw Data'[ROI %])
Funds per Volunteer = DIVIDE([Total Funds Raised], [Total Volunteers])
Cost Efficiency = DIVIDE([Total Funds Raised], [Total Campaign Cost])
```

---

## Dashboard Layout (5 pages)

### Page 1 — Overview
- **Card**: Total Funds Raised, Total Volunteers, Total Beneficiaries
- **Donut chart**: Donation Sources
- **Bar chart**: Top campaign by funds raised
- **Slicer**: Region, Campaign Name, Date range

### Page 2 — Donation Trends
- **Line chart**: Monthly donation trends (X: Month, Y: Total Funds Raised)
- **Area chart**: Cumulative funds over time
- **Table**: Month-over-month growth %

### Page 3 — Campaign Comparison
- **Clustered bar chart**: Funds Raised vs Campaign Cost by campaign
- **Scatter plot**: Cost vs Funds Raised (size = beneficiaries)
- **Matrix**: Campaign × Donation Source with funds

### Page 4 — Volunteer Statistics
- **Stacked column**: Volunteers by campaign and month
- **Line chart**: Volunteer growth trend
- **KPI**: Funds per volunteer by campaign

### Page 5 — Geographic Distribution
- **Filled map** or **bar chart**: Funds by Region
- **Treemap**: Region → Campaign → Funds
- **Table**: Region summary (funds, volunteers, beneficiaries, cost)

---

## Import Steps

1. Open **Power BI Desktop**
2. **Get Data** → **Excel** → select `output/ngo_campaign_analysis.xlsx`
3. Load all sheets; set **Raw Data** as the primary fact table
4. **Modeling** → add calculated columns and measures above
5. Build visuals per page layout
6. Apply a consistent theme (e.g., NGO blue/green palette)
7. Publish to Power BI Service for sharing

---

## Key Insights to Highlight

| Insight | Visual |
|---------|--------|
| Disaster Relief Fund is top fundraiser | Campaign comparison bar |
| Donations grew ~15% Jan→Jun | Donation trends line |
| Volunteer count up ~40% | Volunteer growth chart |
| Individual donors lead (~40%) | Donation sources donut |
| All campaigns ROI > 100% | Cost vs funds scatter |
