import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create a sample CSV file if it doesn't exist
filename = "students.csv"

if not os.path.exists(filename):
    sample_data = {
        "Name": ["Aarav", "Bhavna", "Chirag", "Diya", "Eshan", "Farah",
                 "Gaurav", "Hina", "Ishaan", "Jiya", "Kabir", "Meera"],
        "Study_Hours": [15, 11, 8, 4, 17, 13, 6, 10, 9, 3, 18, 12],
        "Math": [88, 76, 64, 45, 92, 81, np.nan, 73, 69, 40, 95, 79],
        "Science": [85, 80, 68, 50, 90, 84, 58, 75, np.nan, 44, 93, 82],
        "English": [82, 77, 71, 58, 85, 88, 62, np.nan, 74, 52, 89, 80]
    }
    pd.DataFrame(sample_data).to_csv(filename, index=False)
    print("Created sample file:", filename)

# 2. Load the CSV data
df = pd.read_csv(filename)
print("\n--- Raw Data ---")
print(df.head())

# 3. Check and fix missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

subjects = ["Math", "Science", "English"]

for sub in subjects:
    if df[sub].isnull().any():
        mean_val = round(df[sub].mean(), 1)
        df[sub] = df[sub].fillna(mean_val)
        print(f"Filled missing values in {sub} with {mean_val}")

# 4. Calculate total, average, grade, and pass/fail
df["Total"] = np.sum(df[subjects], axis=1)
df["Average"] = np.round(np.mean(df[subjects], axis=1), 2)

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(get_grade)
df["Result"] = np.where(df["Average"] >= 60, "Pass", "Fail")

# 5. Summary and insights
print("\n--- Student Results ---")
print(df[["Name", "Total", "Average", "Grade", "Result"]])

class_avg = round(np.mean(df["Average"]), 2)
pass_count = (df["Result"] == "Pass").sum()
fail_count = (df["Result"] == "Fail").sum()
pass_rate = round((pass_count / len(df)) * 100, 1)

top_student = df.loc[df["Average"].idxmax()]
lowest_student = df.loc[df["Average"].idxmin()]
subject_avgs = df[subjects].mean().round(2)
corr = round(np.corrcoef(df["Study_Hours"], df["Average"])[0, 1], 2)

print("\n--- Summary Findings ---")
print(f"Total Students : {len(df)}")
print(f"Class Average  : {class_avg}")
print(f"Pass / Fail    : {pass_count} Passed, {fail_count} Failed ({pass_rate}% pass rate)")
print(f"Top Performer  : {top_student['Name']} ({top_student['Average']}%)")
print(f"Lowest Score   : {lowest_student['Name']} ({lowest_student['Average']}%)")
print("\nSubject Averages:")
print(subject_avgs)
print(f"\nStudy Hours vs Average Score Correlation: {corr}")

# Save the updated table to a new CSV
df.to_csv("students_analyzed.csv", index=False)
print("\nSaved results to students_analyzed.csv")

# 6. Basic charts
plt.figure(figsize=(14, 4))

# Subject averages
plt.subplot(1, 3, 1)
plt.bar(subjects, subject_avgs, color="skyblue", edgecolor="black")
plt.title("Average Score by Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)

# Grade distribution
plt.subplot(1, 3, 2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
plt.bar(grade_counts.index, grade_counts.values, color="lightgreen", edgecolor="black")
plt.title("Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("No. of Students")

# Study hours vs average score
plt.subplot(1, 3, 3)
plt.scatter(df["Study_Hours"], df["Average"], color="coral")
plt.title("Study Hours vs Average Score")
plt.xlabel("Study Hours / Week")
plt.ylabel("Average Score")

plt.tight_layout()
plt.savefig("student_charts.png")
plt.show()
