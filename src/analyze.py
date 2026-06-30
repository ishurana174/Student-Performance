from src.transform import df

print("....MODULE 6 : DATA ANALYSIS....") 

print("Average Marks :", round(df["Marks"].mean(), 2))
print("Highest Marks :", df["Marks"].max())
print("Lowest Marks :", df["Marks"].min())

print("Average Attendance :", round(df["Attendance"].mean(), 2))
print("Average Study Hours :", round(df["StudyHours"].mean(), 2))

total_students = len(df)

passed_students = len(df[df["Result"] == "Pass"])
failed_students = len(df[df["Result"] == "Fail"])

pass_percentage = (passed_students / total_students) * 100
fail_percentage = (failed_students / total_students) * 100

print("Pass Percentage :", round(pass_percentage, 2), "%")
print("Fail Percentage :", round(fail_percentage, 2), "%")

print(df["Grade"].value_counts())


print("....MODULE 7 : SORTING....")


print(df.sort_values(by="Marks", ascending=False))

print(df.sort_values(by="Attendance", ascending=False))

print(df.sort_values(by="StudyHours", ascending=False))


print("....MODULE 8 : GROUPING....")


print(df.groupby("Grade")["Marks"].mean())

print(df.groupby("Grade")["ID"].count())

print(df.groupby("Grade")["Attendance"].mean())


print("....MODULE 9 : STATISTICAL....")

print(df[["StudyHours", "Attendance", "Marks"]].mean())

print(df[["StudyHours", "Attendance", "Marks"]].median())

print(df[["StudyHours", "Attendance", "Marks"]].mode())

print(df[["StudyHours", "Attendance", "Marks"]].std())

print(df[["StudyHours", "Attendance", "Marks"]].var())

print(df[["StudyHours", "Attendance", "Marks"]].corr())