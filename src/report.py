from src.transform import df
import pandas as pd

print("....MODULE 10 : REPORT GENERATION....")

total_students = len(df)
passed_students = len(df[df["Result"] == "Pass"])
failed_students = len(df[df["Result"] == "Fail"])

highest_marks = df["Marks"].max()
lowest_marks = df["Marks"].min()

average_marks = round(df["Marks"].mean(), 2)
average_attendance = round(df["Attendance"].mean(), 2)

report = pd.DataFrame({
    "Total Students": [total_students],
    "Passed Students": [passed_students],
    "Failed Students": [failed_students],
    "Highest Marks": [highest_marks],
    "Lowest Marks": [lowest_marks],
    "Average Marks": [average_marks],
    "Average Attendance": [average_attendance]
})

report.to_csv("output/report.csv", index=False)

print(report)

print(df["Grade"].value_counts())
