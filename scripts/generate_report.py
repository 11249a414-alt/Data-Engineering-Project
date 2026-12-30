
import os
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak
)

os.makedirs("reports", exist_ok=True)

pdf_path = "reports/Student_Performance_Project_Report.pdf"

# Load summary results
summary = pd.read_csv("reports/student_performance_summary.csv")

document = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()
story = []

title_style = ParagraphStyle(
    "ProjectTitle",
    parent=styles["Title"],
    fontSize=20,
    leading=26,
    textColor=colors.darkblue,
    alignment=1,
    spaceAfter=18
)

heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading2"],
    textColor=colors.darkblue,
    spaceBefore=12,
    spaceAfter=8
)

# Title
story.append(Paragraph(
    "STUDENT PERFORMANCE DATA PROCESSING AND ANALYTICS PIPELINE",
    title_style
))

story.append(Paragraph(
    "Data Engineering Project Report",
    styles["Heading2"]
))
story.append(Spacer(1, 15))

# Introduction
story.append(Paragraph("1. Introduction", heading_style))
story.append(Paragraph(
    "This project develops a data processing and analytics pipeline "
    "using student academic performance datasets. It processes "
    "Mathematics and Portuguese student records to generate "
    "structured datasets, performance summaries and visualizations.",
    styles["BodyText"]
))

# Objectives
story.append(Paragraph("2. Project Objectives", heading_style))
objectives = [
    "Load student performance datasets.",
    "Inspect and clean the data.",
    "Transform academic grades into performance categories.",
    "Calculate subject-wise performance statistics.",
    "Generate charts and analytical reports."
]

for objective in objectives:
    story.append(Paragraph("• " + objective, styles["BodyText"]))
    story.append(Spacer(1, 5))

# Technologies
story.append(Paragraph("3. Tools and Technologies", heading_style))
story.append(Paragraph(
    "Programming Language: Python 3.12<br/>"
    "Libraries: Pandas, NumPy, Matplotlib, ReportLab<br/>"
    "Environment: Visual Studio Code / PowerShell<br/>"
    "Dataset Source: UCI Machine Learning Repository",
    styles["BodyText"]
))

# Methodology
story.append(Paragraph("4. Project Methodology", heading_style))
steps = [
    "Dataset collection and loading",
    "Data inspection and validation",
    "Data cleaning and duplicate removal",
    "Performance category transformation",
    "Statistical analysis",
    "Visualization and report generation"
]

for index, step in enumerate(steps, 1):
    story.append(Paragraph(
        f"{index}. {step}",
        styles["BodyText"]
    ))
    story.append(Spacer(1, 5))

# Results table
story.append(Paragraph("5. Performance Analysis Results", heading_style))

table_data = [
    ["Subject", "Students", "Average Grade", "Highest", "Lowest"]
]

for _, row in summary.iterrows():
    table_data.append([
        row["Subject"],
        str(int(row["Total Students"])),
        f'{row["Average Final Grade"]:.2f}',
        str(int(row["Highest Grade"])),
        str(int(row["Lowest Grade"]))
    ])

results_table = Table(
    table_data,
    colWidths=[1.35*inch, 0.85*inch, 1.1*inch, 0.75*inch, 0.7*inch]
)

results_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 7),
    ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke)
]))

story.append(results_table)
story.append(Spacer(1, 15))

# Visualizations
story.append(PageBreak())
story.append(Paragraph("6. Data Visualizations", heading_style))

chart_files = [
    ("Average Student Performance", "charts/average_performance.png"),
    ("Student Grade Distribution", "charts/grade_distribution.png"),
    ("Performance Category Comparison", "charts/performance_categories.png")
]

for chart_title, chart_path in chart_files:
    if os.path.exists(chart_path):
        story.append(Paragraph(chart_title, styles["Heading3"]))
        chart = Image(chart_path, width=6*inch, height=3.4*inch)
        chart.hAlign = "CENTER"
        story.append(chart)
        story.append(Spacer(1, 15))

# Conclusion
story.append(Paragraph("7. Conclusion", heading_style))
story.append(Paragraph(
    "The project successfully processed two student performance "
    "datasets and generated cleaned CSV files, analytical summaries "
    "and visualizations. The pipeline demonstrates how Python-based "
    "data engineering techniques can convert raw educational data "
    "into structured information for academic analysis.",
    styles["BodyText"]
))

# Dataset reference
story.append(Paragraph("8. Dataset Reference", heading_style))
story.append(Paragraph(
    "UCI Machine Learning Repository – Student Performance Dataset<br/>"
    "https://archive.ics.uci.edu/dataset/320/student",
    styles["BodyText"]
))

document.build(story)

print("PROJECT REPORT GENERATED SUCCESSFULLY!")
print("PDF location:", pdf_path)
