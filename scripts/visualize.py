
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Load processed datasets
math_df = pd.read_csv("outputs/cleaned_math_students.csv")
port_df = pd.read_csv("outputs/cleaned_portuguese_students.csv")

# Chart 1: Average grades comparison
subjects = ["Mathematics", "Portuguese"]
averages = [math_df["G3"].mean(), port_df["G3"].mean()]

plt.figure(figsize=(8, 5))
plt.bar(subjects, averages)
plt.title("Average Student Performance by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Final Grade")
plt.ylim(0, 20)
plt.tight_layout()
plt.savefig("charts/average_performance.png")
plt.close()

# Chart 2: Grade distribution
plt.figure(figsize=(8, 5))
plt.hist(math_df["G3"], bins=range(0, 22, 2), alpha=0.6, label="Mathematics")
plt.hist(port_df["G3"], bins=range(0, 22, 2), alpha=0.6, label="Portuguese")
plt.title("Student Final Grade Distribution")
plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.legend()
plt.tight_layout()
plt.savefig("charts/grade_distribution.png")
plt.close()

# Chart 3: Performance categories
category_order = [
    "Excellent",
    "Good",
    "Average",
    "Needs Improvement"
]

math_counts = math_df["Performance"].value_counts().reindex(category_order, fill_value=0)
port_counts = port_df["Performance"].value_counts().reindex(category_order, fill_value=0)

comparison = pd.DataFrame({
    "Mathematics": math_counts,
    "Portuguese": port_counts
})

comparison.plot(kind="bar", figsize=(9, 5))
plt.title("Student Performance Categories")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("charts/performance_categories.png")
plt.close()

print("All 3 charts generated successfully!")
print("Check the charts folder.")
