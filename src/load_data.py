import pandas as pd

print("....MODULE 1 : DATA LOADING....") 

df = pd.read_csv("data/student_dataset_v2.csv")

print(df.head())

print(df.tail())

print(df.shape)

print(df.columns)

print(df.dtypes)


print("MODULE 2 : DATA INSPECTION")

print(df.isnull().sum())

print(df.duplicated().sum())

print(df.describe())

print(df.memory_usage())

print(df.info())