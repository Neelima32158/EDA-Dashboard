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
#check missing values
print("\n missing values")
print(df.isnull().sum())
# Fill missing values in object columns with 'Unknown'
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna("Unknown")
#check duplicate records
print("\n duplicate records")
print(df.duplicated().isnull())
#remove duplicates
df.drop_duplicates(inplace=True)
df.to_csv("netflix_titles_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")