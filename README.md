# Task 2: Exploratory Data Analysis (EDA)

## Internship
AI & ML Internship – Elevate Labs

## Objective
The objective of this task is to understand the Titanic dataset using statistical analysis and data visualizations. Exploratory Data Analysis helps identify patterns, trends, relationships, and missing values in the dataset.

## Dataset
- Dataset: Titanic Dataset
- Total Rows: 891
- Total Columns: 12
- File: `dataset/titanic.csv`

## Tools and Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly

## Analysis Performed
1. Loaded and explored the Titanic dataset.
2. Checked dataset shape and data types.
3. Identified missing values.
4. Calculated summary statistics.
5. Created an age distribution histogram.
6. Created an age boxplot.
7. Visualized fare distribution.
8. Analyzed passenger survival counts.
9. Compared survival by gender.
10. Compared survival by passenger class.
11. Created a correlation heatmap.
12. Created a pairplot.

## Key Findings
- The dataset contains 891 passengers and 12 columns.
- 342 passengers survived (38.38%).
- 549 passengers did not survive (61.62%).
- The average passenger age is approximately 29.70 years.
- The average ticket fare is approximately 32.20.
- Female survival rate was approximately 74.20%.
- Male survival rate was approximately 18.89%.
- First-class survival rate was approximately 62.96%.
- Second-class survival rate was approximately 47.28%.
- Third-class survival rate was approximately 24.24%.
- The Age column contains 177 missing values.
- The Cabin column contains 687 missing values.
- The Embarked column contains 2 missing values.

## Visualizations
All generated visualizations are saved in the `screenshots` folder.

## Conclusion
Exploratory Data Analysis helped identify important patterns in the Titanic dataset. The analysis showed differences in survival rates based on gender and passenger class. Visualizations and statistical summaries helped understand the distribution of data, missing values, and relationships between numerical features.

## Project Structure
```text
ElevateLabs_Task2/
│
├── dataset/
│   └── titanic.csv
│
├── screenshots/
│   ├── missing_values.png
│   ├── age_distribution.png
│   ├── age_boxplot.png
│   ├── fare_distribution.png
│   ├── survival_count.png
│   ├── survival_by_gender.png
│   ├── survival_by_class.png
│   ├── correlation_heatmap.png
│   └── pairplot.png
│
├── eda_analysis.py
├── README.md
└── .gitignore
