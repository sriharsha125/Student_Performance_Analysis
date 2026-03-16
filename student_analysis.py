# Data Cleaning and Visualization Project
# Student Performance Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. Load Dataset
# -----------------------------
# Replace with your dataset path
file_path = "students.csv"

df = pd.read_csv(file_path)

print("First 5 rows of dataset:")
print(df.head())

# -----------------------------
# 2. Dataset Information
# -----------------------------
print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# 3. Remove Duplicate Rows
# -----------------------------
df = df.drop_duplicates()
print("\nDuplicates removed.")

# -----------------------------
# 4. Handle Missing Values
# -----------------------------
df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].mean())
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())
df['Final_Score'] = df['Final_Score'].fillna(df['Final_Score'].mean())

print("\nMissing values handled.")

# -----------------------------
# 5. Outlier Removal
# -----------------------------
# Remove unrealistic study hours
df = df[df['Study_Hours'] <= 12]

print("\nOutliers removed.")

# -----------------------------
# 6. Basic Statistics
# -----------------------------
print("\nDataset Statistics:")
print(df.describe())

# -----------------------------
# 7. Visualization Settings
# -----------------------------
sns.set(style="whitegrid")

# -----------------------------
# 8. Study Hours vs Final Score
# -----------------------------
plt.figure()
sns.scatterplot(x='Study_Hours', y='Final_Score', data=df)
plt.title("Study Hours vs Final Score")
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.show()

# -----------------------------
# 9. Attendance Distribution
# -----------------------------
plt.figure()
sns.histplot(df['Attendance'], kde=True)
plt.title("Attendance Distribution")
plt.xlabel("Attendance")
plt.show()

# -----------------------------
# 10. Gender vs Final Score
# -----------------------------
plt.figure()
sns.boxplot(x='Gender', y='Final_Score', data=df)
plt.title("Gender vs Final Score")
plt.show()

# -----------------------------
# 11. Correlation Heatmap
# -----------------------------
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# -----------------------------
# 12. Save Clean Dataset
# -----------------------------
df.to_csv("cleaned_students_data.csv", index=False)

print("\nCleaned dataset saved as cleaned_students_data.csv")
print("\nProject Completed Successfully!")
