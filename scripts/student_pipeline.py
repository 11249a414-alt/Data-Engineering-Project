
import pandas as pd
import numpy as np
import os

# Project folder paths
DATA_DIR = "data"
OUTPUT_DIR = "outputs"
REPORT_DIR = "reports"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

print("=" * 60)
print("STUDENT PERFORMANCE DATA ENGINEERING PIPELINE")
print("=" * 60)

# 1. Load datasets
math_df = pd.read_csv(
    os.path.join(DATA_DIR, "student-mat.csv"),
    sep=";"
)

portuguese_df = pd.read_csv(
    os.path.join(DATA_DIR, "student-por.csv"),
    sep=";"
)

print("\n1. DATA LOADING")
print("Mathematics records:", len(math_df))
print("Portuguese records:", len(portuguese_df))

# 2. Inspect datasets
print("\n2. DATASET INFORMATION")
print("Mathematics shape:", math_df.shape)
print("Portuguese shape:", portuguese_df.shape)

# 3. Clean datasets
math_df = math_df.drop_duplicates().copy()
portuguese_df = portuguese_df.drop_duplicates().copy()

math_df = math_df.fillna({
    col: math_df[col].median()
    for col in math_df.select_dtypes(include=np.number).columns
})

portuguese_df = portuguese_df.fillna({
    col: portuguese_df[col].median()
    for col in portuguese_df.select_dtypes(include=np.number).columns
})

print("\n3. DATA CLEANING")
print("Mathematics missing values:", math_df.isnull().sum().sum())
print("Portuguese missing values:", portuguese_df.isnull().sum().sum())

# 4. Add performance categories
def categorize_performance(score):
    if score >= 15:
        return "Excellent"
    elif score >= 10:
        return "Good"
    elif score >= 8:
        return "Average"
    else:
        return "Needs Improvement"

math_df["Performance"] = math_df["G3"].apply(categorize_performance)
portuguese_df["Performance"] = portuguese_df["G3"].apply(categorize_performance)

# 5. Save cleaned datasets
math_df.to_csv(
    os.path.join(OUTPUT_DIR, "cleaned_math_students.csv"),
    index=False
)

portuguese_df.to_csv(
    os.path.join(OUTPUT_DIR, "cleaned_portuguese_students.csv"),
    index=False
)

print("\n4. DATA TRANSFORMATION")
print("Performance categories added.")
print("Cleaned CSV files saved.")

# 6. Generate summary report
summary = pd.DataFrame({
    "Subject": ["Mathematics", "Portuguese"],
    "Total Students": [len(math_df), len(portuguese_df)],
    "Average Final Grade": [math_df["G3"].mean(), portuguese_df["G3"].mean()],
    "Highest Grade": [math_df["G3"].max(), portuguese_df["G3"].max()],
    "Lowest Grade": [math_df["G3"].min(), portuguese_df["G3"].min()]
})

summary.to_csv(
    os.path.join(REPORT_DIR, "student_performance_summary.csv"),
    index=False
)

print("\n5. PERFORMANCE ANALYSIS")
print(summary.to_string(index=False))

# 7. Performance category counts
category_summary = pd.concat([
    math_df["Performance"].value_counts().rename("Mathematics"),
    portuguese_df["Performance"].value_counts().rename("Portuguese")
], axis=1).fillna(0).astype(int)

category_summary.to_csv(
    os.path.join(REPORT_DIR, "performance_category_summary.csv")
)

print("\n6. CATEGORY ANALYSIS")
print(category_summary)

print("\nPIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 60)
