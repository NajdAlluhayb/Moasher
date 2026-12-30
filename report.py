
import pandas as pd
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart

# Load data
df = pd.read_csv("processed_sales.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Report dates
report_date = datetime.now().strftime("%d %B %Y")
start_date = df["Date"].min().strftime("%d %b %Y")
end_date = df["Date"].max().strftime("%d %b %Y")

# Calculate KPIs
total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
average_order = total_revenue / total_orders
total_cups = df["Quantity"].sum()

product_sales = df.groupby("Product")["Quantity"].sum()
hourly_orders = df.groupby("Hour")["Order_ID"].nunique()
daily_revenue = df.groupby("Date")["Revenue"].sum()

best_seller = product_sales.idxmax()
least_seller = product_sales.idxmin()
peak_hour = hourly_orders.idxmax()

best_day = daily_revenue.idxmax()
lowest_day = daily_revenue.idxmin()

# Brand colors
brown = colors.HexColor("#644535")
cream = colors.HexColor("#F3EBDD")
beige = colors.HexColor("#D6C4AD")

# Create PDF
doc = SimpleDocTemplate(
    "sales_report.pdf",
    pagesize=A4,
    topMargin=35,
    bottomMargin=35
)

styles = getSampleStyleSheet()
styles["Title"].textColor = brown
styles["Heading2"].textColor = brown
styles["Normal"].leading = 14

elements = []

# Header
elements.append(Paragraph("Moasher.", styles["Title"]))
elements.append(Paragraph(
    "Automated Sales Analytics Report", styles["Normal"]
))
elements.append(Spacer(1, 8))
elements.append(Paragraph(
    f"Generated: {report_date}", styles["Normal"]
))
elements.append(Paragraph(
    f"Reporting Period: {start_date} - {end_date}",
    styles["Normal"]
))
elements.append(Spacer(1, 12))

# KPI table
elements.append(Paragraph(
    "Key Performance Indicators", styles["Heading2"]
))

data = [
    ["Metric", "Result"],
    ["Total Revenue", f"{total_revenue:,.2f} SAR"],
    ["Total Orders", f"{total_orders:,}"],
    ["Average Order Value", f"{average_order:.2f} SAR"],
    ["Total Cups Sold", f"{total_cups:,}"],
    ["Best Seller", best_seller],
    ["Peak Hour", f"{int(peak_hour):02d}:00"]
]

table = Table(data, colWidths=[230, 200])

table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), brown),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("BACKGROUND", (0, 1), (-1, -1), cream),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ("TOPPADDING", (0, 0), (-1, -1), 7),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.white)
]))

elements.append(table)
elements.append(Spacer(1, 12))

# Daily revenue chart
elements.append(Paragraph(
    "Daily Revenue Trend (SAR)", styles["Heading2"]
))

drawing = Drawing(440, 165)

chart = VerticalBarChart()
chart.x = 45
chart.y = 35
chart.width = 380
chart.height = 115

chart.data = [daily_revenue.tolist()]

chart.categoryAxis.categoryNames = [
    date.strftime("%d/%m") if i % 3 == 0 else ""
    for i, date in enumerate(daily_revenue.index)
]

chart.categoryAxis.labels.fontSize = 7
chart.valueAxis.labels.fontSize = 8
chart.valueAxis.valueMin = 0

chart.bars[0].fillColor = brown
chart.bars[0].strokeColor = brown
chart.barSpacing = 1

drawing.add(chart)
elements.append(drawing)

# Business insights
elements.append(Paragraph(
    "Business Insights", styles["Heading2"]
))

insights = [
    f"{best_seller} leads product sales with "
    f"{product_sales.max():,} cups sold.",

    f"{least_seller} recorded the lowest sales volume "
    f"with {product_sales.min():,} cups.",

    f"Peak demand occurs at {int(peak_hour):02d}:00 "
    f"with {hourly_orders.max():,} orders.",

    f"Highest daily revenue: {best_day.strftime('%d %b')} "
    f"({daily_revenue.max():,.2f} SAR).",

    f"Lowest daily revenue: {lowest_day.strftime('%d %b')} "
    f"({daily_revenue.min():,.2f} SAR)."
]

for insight in insights:
    elements.append(Paragraph(
        "- " + insight, styles["Normal"]
    ))

elements.append(Spacer(1, 10))

# Recommendations
elements.append(Paragraph(
    "Business Recommendations", styles["Heading2"]
))

recommendations = [
    f"Prioritize inventory availability for {best_seller}.",

    f"Schedule additional staff around "
    f"{int(peak_hour):02d}:00 to handle peak demand.",

    f"Evaluate promotions for {least_seller} "
    "to improve its sales performance.",

    f"Test product bundles to increase average order "
    f"value above {average_order:.2f} SAR."
]

for recommendation in recommendations:
    elements.append(Paragraph(
        "- " + recommendation, styles["Normal"]
    ))

# Generate PDF
doc.build(elements)

print("sales report generated successfully!")
