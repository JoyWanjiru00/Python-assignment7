# 📊 Data Analysis & Visualization with Pandas, Matplotlib, and Seaborn

This project demonstrates how to **load, clean, analyze, and visualize data** from a CSV file using Python.  
It is designed for datasets such as the [Sample Sales Data](https://www.kaggle.com/datasets/kyanyoga/sample-sales-data) available on Kaggle, but you can adapt it to any CSV dataset.

---

## 🚀 Features

1. **Data Loading & Cleaning**
   - Loads a CSV dataset with error handling.
   - Inspects the dataset structure and missing values.
   - Cleans missing data by:
     - Dropping columns with more than 50% missing values.
     - Filling numeric missing values with the column mean.
     - Filling categorical missing values with the column mode.

2. **Basic Data Analysis**
   - Computes descriptive statistics (`mean`, `median`, `std`, etc.).
   - Performs **group-by analysis** on a categorical column.
   - Identifies patterns and insights (e.g., average sales per region or category).

3. **Data Visualization**
   Generates four customized plots:
   - 📈 **Line Chart**: Shows trends over time (e.g., sales over dates).
   - 📊 **Bar Chart**: Compares averages across categories.
   - 📉 **Histogram**: Displays the distribution of a numerical column.
   - 🔵 **Scatter Plot**: Visualizes relationships between two numerical variables, colored by category.

---

