import pandas as pd
df=pd.read_csv("netflix_titles.csv")
#print 5 rows
print("First 5 rows:")
print(df.head())
#dataset information
print("\nDataset Info:")
df.info()
#columns
print("\nColumns:")
print(df.columns)
#dataset shape
print("\nShape:")
print(df.shape)
#summary
print("\nSummary:")
print(df.describe(include='all'))
