from src.clean_data import df

print("....MODULE 4 : DATA TRANSFORMATION....")

# Grade Column
grade = []

for marks in df["Marks"]:

    if marks >= 90:
        grade.append("A")
    elif marks >= 80:
        grade.append("B")
    elif marks >= 70:
        grade.append("C")
    elif marks >= 60:
        grade.append("D")
    else:
        grade.append("F")

df["Grade"] = grade


# Result Column
result = []

for marks in df["Marks"]:

    if marks >= 40:
        result.append("Pass")
    else:
        result.append("Fail")

df["Result"] = result


# Performance Score
df["Performance Score"] = (
    (df["Marks"] * 0.6) +
    (df["Attendance"] * 0.3) +
    (df["StudyHours"] * 0.1)
)

df["Performance Score"] = df["Performance Score"].round(2)




print("....MODULE 5 : DATA FILTERING....")

# Top Performing Students
toppers = df[df["Marks"] >= 90]
toppers.to_csv("output/toppers.csv", index=False)

# Failed Students
failed_students = df[df["Result"] == "Fail"]
failed_students.to_csv("output/failed_students.csv", index=False)

# Attendance Below 75%
low_attendance = df[df["Attendance"] < 75]
low_attendance.to_csv("output/low_attendance.csv", index=False)

# Study Hours More Than 8
high_study = df[df["StudyHours"] > 8]
high_study.to_csv("output/high_study_hours.csv", index=False)

print("Top Students :", len(toppers))
print("Failed Students :", len(failed_students))
print("Low Attendance :", len(low_attendance))
print("High Study Hours :", len(high_study))
