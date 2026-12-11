import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Titanic dataset
df = pd.read_csv("dataset/titanic.csv")

# Display first 5 rows
print(df.head())
# Display dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nTotal Rows:")
print(df.shape[0])

print("\nTotal Columns:")
print(df.shape[1])
# Display dataset information
print("\nDataset Information:")
df.info()
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Visualize missing values
missing_values = df.isnull().sum()

missing_values = missing_values[missing_values > 0]

plt.figure(figsize=(8, 5))
missing_values.plot(kind='bar')

plt.title("Missing Values in Titanic Dataset")
plt.xlabel("Columns")
plt.ylabel("Number of Missing Values")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("screenshots/missing_values.png")
plt.show()
# Summary Statistics
print("\nSummary Statistics:")
print(df.describe())
# Age Distribution Histogram
plt.figure(figsize=(8, 5))

plt.hist(df['Age'].dropna(), bins=20)

plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")

plt.tight_layout()
plt.savefig("screenshots/age_distribution.png")
plt.show()
# Age Boxplot
plt.figure(figsize=(8, 5))

sns.boxplot(x=df['Age'])

plt.title("Boxplot of Passenger Ages")
plt.xlabel("Age")

plt.tight_layout()
plt.savefig("screenshots/age_boxplot.png")
plt.show()
# Age Boxplot
plt.figure(figsize=(8, 5))

sns.boxplot(x=df['Age'])

plt.title("Boxplot of Passenger Ages")
plt.xlabel("Age")

plt.tight_layout()
plt.savefig("screenshots/age_boxplot.png")
plt.show()
# Fare Distribution Histogram
plt.figure(figsize=(8, 5))
plt.hist(df['Fare'], bins=20)
plt.title("Fare Distribution of Titanic Passengers")
plt.xlabel("Fare")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.savefig("screenshots/fare_distribution.png")
plt.show()
# Survival Count Plot
plt.figure(figsize=(8, 5))
sns.countplot(x='Survived', data=df)
plt.title("Survival Count of Titanic Passengers")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.savefig("screenshots/survival_count.png")
plt.show()
# Survival by Gender
plt.figure(figsize=(8, 5))
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title("Survival Count by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.legend(title="Survived", labels=["No", "Yes"])
plt.tight_layout()
plt.savefig("screenshots/survival_by_gender.png")
plt.show()
# Survival by Passenger Class
plt.figure(figsize=(8, 5))
sns.countplot(x='Pclass', hue='Survived', data=df)
plt.title("Survival Count by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.legend(title="Survived", labels=["No", "Yes"])
plt.tight_layout()
plt.savefig("screenshots/survival_by_class.png")
plt.show()
# Correlation Heatmap
plt.figure(figsize=(10, 7))

numeric_df = df.select_dtypes(include=['number'])
correlation = numeric_df.corr()

sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt='.2f')

plt.title("Correlation Heatmap of Titanic Dataset")
plt.tight_layout()
plt.savefig("screenshots/correlation_heatmap.png")
plt.show()
# Pairplot of Numerical Features
sns.pairplot(df[['Survived', 'Pclass', 'Age', 'Fare']].dropna())
plt.savefig("screenshots/pairplot.png")
plt.show()
# EDA Findings
print("\n========== EDA FINDINGS ==========")

print("\nSurvival Distribution:")
print(df['Survived'].value_counts())

print("\nSurvival Percentage:")
print(df['Survived'].value_counts(normalize=True) * 100)

print("\nSurvival by Gender:")
print(df.groupby('Sex')['Survived'].mean() * 100)

print("\nSurvival by Passenger Class:")
print(df.groupby('Pclass')['Survived'].mean() * 100)

print("\nAverage Age:")
print(df['Age'].mean())

print("\nAverage Fare:")
print(df['Fare'].mean())

print("\n==================================")