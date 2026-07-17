import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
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
print(df.duplicated().sum())
#remove duplicates
df.drop_duplicates(inplace=True)
df.to_csv("netflix_titles_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
plt.figure(figsize=(8,5))
plt.hist(df["release_year"], bins=20)
plt.title("Release Year Distribution")
plt.xlabel("Release Year")
plt.ylabel("Frequency")
plt.show()
# Count Plot
plt.figure(figsize=(6,4))
sns.countplot(x="type", data=df)
plt.title("Movies vs TV Shows")
plt.show()
plt.figure(figsize=(8,5))
sns.boxplot(x=df["release_year"])
plt.title("Release Year Box Plot")
plt.show()

# Correlation Matrix
corr = df.corr(numeric_only=True)
print(corr)
# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
# Pair Plot
sns.pairplot(df.select_dtypes(include="number"))
plt.show()
