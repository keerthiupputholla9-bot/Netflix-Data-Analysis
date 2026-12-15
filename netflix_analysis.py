# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# 2. Load the Netflix dataset
df = pd.read_csv("netflix_titles.csv", encoding='latin1')

# 3. Display first five recordsk
print("FIRST FIVE RECORDS")
print(df.head())

# 4. Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# 5. Check number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# 6. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 7. Count Movies and TV Shows
print("\nCONTENT TYPES")
print(df["type"].value_counts())

# 8. Display top 10 countries
print("\nTOP 10 COUNTRIES")
print(df["country"].value_counts().head(10))

# 9. Plot Movies vs TV Shows
df["type"].value_counts().plot(kind="bar")

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.show()