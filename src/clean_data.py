from src.load_data import df

print("....MODULE 3 : DATA CLEANING....")

# Duplicate Records
print("Duplicate Records :", df.duplicated().sum())

df = df.drop_duplicates()

# Fill Missing Values in Marks Column
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Attendance Validation
df = df[(df["Attendance"] >= 0) & (df["Attendance"] <= 100)]

# Study Hours Validation
df = df[df["StudyHours"] >= 0]

# Marks Validation
df = df[(df["Marks"] >= 0) & (df["Marks"] <= 100)]


print("Total Records :", len(df))

# Save Cleaned Data
df.to_csv("cleaned_data.csv", index=False)
