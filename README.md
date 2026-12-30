
# Moasher | مؤشر

Automated Sales Analytics & Reporting System

## Project Overview

Moasher is a sales analytics system that automates
data processing, analyzes coffee shop sales performance,
and generates business insights through an interactive
dashboard and automated PDF reports.

## Technologies

- Python
- Pandas
- Power BI
- ReportLab

## Key Features

- Automated data validation and processing
- Sales performance analysis
- Interactive Power BI dashboard
- Automated PDF reporting
- Data-driven business recommendations
- Single-command automation pipeline

## Dashboard Preview

![Moasher Dashboard](images/dashboard.png)

## Key Findings
| Metric | Result |
|---|---|
| Total Revenue | 26,955 SAR |
| Total Orders | 1,000 |
| Average Order Value | 26.96 SAR |
| Best-Selling Product | Latte |
| Peak Hour | 6:00 PM |

## Dataset

The project uses a synthetic dataset of 1,000
coffee shop sales transactions.

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the automation pipeline:

```bash
python main.py
```

The system automatically generates:

- processed_sales.csv
- sales_report.pdf

Open the Power BI dashboard and select Refresh
to update the visualizations.

## Using Your Own Data

1. Replace `coffee_sales.csv` with your own sales dataset.
2. Ensure the dataset contains the following columns:

   - Order_ID
   - Date
   - Time (HH:MM)
   - Product
   - Quantity
   - Price

3. Run `python main.py` to process the data and generate the PDF report.
4. Open `dashboard.pbix` in Power BI Desktop.
5. Update the data source path to your local `processed_sales.csv` file.
6. Refresh the dashboard to view your updated sales analytics.


## Author

Najd Alluhayb  
Computer Science Student
