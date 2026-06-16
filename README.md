<<<<<<< HEAD
# NGO Campaign Performance Dashboard

Analyze NGO campaign data and build a performance dashboard using **Excel**, **Python (Pandas)**, and **Power BI**.

## Dataset

| Field | Description |
|-------|-------------|
| Campaign Name | Name of the fundraising campaign |
| Date | Activity date |
| Funds Raised | Donations collected ($) |
| Volunteers Joined | New volunteers recruited |
| Social Media Reach | Social media impressions |
| Number of Beneficiaries | People served |
| Donation Source | Individual / Corporate / Government Grants |
| Campaign Cost | Operating expenses ($) |
| Region | Geographic region |

**7 campaigns** across **5 regions**, **6 months** of data (Jan–Jun 2024).

## Quick Start

```bash
pip install -r requirements.txt
python analysis/campaign_analysis.py
```

### Outputs

| File | Description |
|------|-------------|
| `output/ngo_campaign_dashboard.png` | Full 6-panel dashboard |
| `output/charts/` | Individual chart images |
| `output/ngo_campaign_analysis.xlsx` | Excel workbook with summaries |

## Analysis Results

### 1. Most Successful Campaign
Ranked by total funds raised. **Disaster Relief Fund** leads with the highest cumulative donations and beneficiary reach.

### 2. Monthly Donation Trends
Tracks month-over-month fundraising growth across all campaigns.

### 3. Volunteer Growth
Shows rising volunteer participation, with peak months tied to high-visibility campaigns.

### 4. Donation Sources
Breakdown by Individual Donors, Corporate Sponsors, and Government Grants.

### 5. Cost vs Funds Raised
ROI analysis — every campaign returns more than its cost (ROI > 100%).

## Dashboard Visualizations

| Visualization | Chart Type |
|---------------|------------|
| Donation Trends | Line chart (monthly) |
| Campaign Comparison | Horizontal bar chart |
| Volunteer Statistics | Bar chart by campaign |
| Geographic Distribution | Pie chart by region |
| Donation Sources | Donut chart |
| Cost vs Funds Raised | Scatter plot |

## Tools

### Excel
Open `output/ngo_campaign_analysis.xlsx` — sheets include Raw Data, Campaign Summary, Monthly Trends, Donation Sources, and Geographic Summary. Use pivot tables and slicers for interactive exploration.

### Python (Pandas)
`analysis/campaign_analysis.py` loads the CSV, runs all analyses, prints a summary report, and exports charts + Excel.

### Power BI
See `powerbi/POWERBI_SETUP.md` for import steps, DAX measures, and a 5-page dashboard layout.

## Project Structure

```
Data analytics/
├── data/
│   └── ngo_campaign_data.csv
├── analysis/
│   └── campaign_analysis.py
├── output/                  (generated)
│   ├── ngo_campaign_dashboard.png
│   ├── ngo_campaign_analysis.xlsx
│   └── charts/
├── powerbi/
│   └── POWERBI_SETUP.md
├── requirements.txt
└── README.md
```
=======
# data_analytics
>>>>>>> 3473f88048621333b6345779fa49fb40ae861649
