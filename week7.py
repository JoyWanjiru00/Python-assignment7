import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Set style for seaborn
sns.set(style="whitegrid")

def load_data(csv_path):
    """Loads a CSV into a DataFrame, handling file-not-found and other errors."""
    try:
        df = pd.read_csv(csv_path)
        print(f"Dataset loaded successfully! Rows: {df.shape[0]}, Columns: {df.shape[1]}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at path: {csv_path}")
        raise
    except pd.errors.ParserError as e:
        print(f"Error parsing CSV: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

def explore_and_clean(df):
    """Explores the DataFrame (head, info, missing values) and cleans missing values by dropping or filling."""
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nData types and non-null counts:")
    print(df.info())
    
    print("\nMissing values per column:")
    print(df.isnull().sum())
    
    # Decide cleaning strategy: drop columns with too many missing, fill others
    # For example: drop columns with >50% missing; fill numeric missing with mean; categorical with mode
    thresh = len(df) * 0.5
    df = df.dropna(axis=1, thresh=thresh)  # drop columns with >50% missing
    
    # For remaining missing values
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if df[col].dtype in ['float64', 'int64']:
                mean_val = df[col].mean()
                df[col] = df[col].fillna(mean_val)
                print(f"Filled missing numeric in {col} with mean = {mean_val:.2f}")
            else:
                mode_val = df[col].mode()[0]
                df[col] = df[col].fillna(mode_val)
                print(f"Filled missing categorical in {col} with mode = {mode_val}")
    
    print("\nAfter cleaning, missing values per column:")
    print(df.isnull().sum())
    return df

def basic_analysis(df, categorical_col, numerical_cols):
    """Performs basic stats and group-by analysis."""
    print("\nStatistical summary of numerical columns:")
    print(df[numerical_cols].describe())
    
    print(f"\nMean of numerical columns grouped by {categorical_col}:")
    grouped = df.groupby(categorical_col)[numerical_cols].mean()
    print(grouped)
    return grouped

def visualize(df, categorical_col, numerical_col1, numerical_col2, time_col=None):
    """Creates 4 visualizations: line chart (if time_col), bar chart, histogram, scatter plot."""
    
    # 1. Line Chart (if time_col provided); else use index
    plt.figure(figsize=(10,6))
    if time_col and time_col in df.columns:
        # ensure time_col is datetime
        try:
            df[time_col] = pd.to_datetime(df[time_col])
        except Exception as e:
            print(f"Warning: Could not convert {time_col} to datetime: {e}")
        # sort by time
        df_sorted = df.sort_values(by=time_col)
        plt.plot(df_sorted[time_col], df_sorted[numerical_col1], label=numerical_col1, color="blue")
        plt.title(f"Trend of {numerical_col1} over time ({time_col})")
        plt.xlabel(time_col)
        plt.ylabel(numerical_col1)
    else:
        plt.plot(df.index, df[numerical_col1], label=numerical_col1, color="blue")
        plt.title(f"{numerical_col1} over sample index")
        plt.xlabel("Sample Index")
        plt.ylabel(numerical_col1)
    plt.legend()
    plt.tight_layout()
    plt.show()
    
    # 2. Bar Chart: average of numerical_col1 by categorical_col
    plt.figure(figsize=(10,6))
    sns.barplot(x=categorical_col, y=numerical_col1, data=df, estimator='mean', palette='viridis')
    plt.title(f"Average {numerical_col1} by {categorical_col}")
    plt.xlabel(categorical_col)
    plt.ylabel(f"Average {numerical_col1}")
    plt.tight_layout()
    plt.show()
    
    # 3. Histogram of numerical_col2
    plt.figure(figsize=(10,6))
    plt.hist(df[numerical_col2].dropna(), bins=20, color="green", edgecolor="black")
    plt.title(f"Histogram of {numerical_col2}")
    plt.xlabel(numerical_col2)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()
    
    # 4. Scatter Plot: numerical_col1 vs numerical_col2
    plt.figure(figsize=(10,6))
    sns.scatterplot(x=numerical_col1, y=numerical_col2, hue=categorical_col, data=df, palette="deep")
    plt.title(f"Scatter: {numerical_col1} vs {numerical_col2} colored by {categorical_col}")
    plt.xlabel(numerical_col1)
    plt.ylabel(numerical_col2)
    plt.tight_layout()
    plt.show()

def main():
    # Path to the CSV — change this to where you downloaded the CSV file
    csv_path = "sample_sales_data.csv"  # e.g. downloaded from Kaggle into working directory
    
    # Load
    df = load_data(csv_path)
    
    # Explore & Clean
    df_clean = explore_and_clean(df)
    
    # Identify categorical and numerical columns for analysis
    # Example: categorical: 'Category' or 'Region' or 'OrderInfo' depending on dataset
    # numerical: some sales, profit, revenue columns
    # Here we assume column names; you will adjust based on your CSV
    categorical_col = 'Category' if 'Category' in df_clean.columns else df_clean.columns[0]
    # pick two numerical columns
    numerical_cols = [col for col in df_clean.select_dtypes(include=['float64','int64']).columns]
    # ensure there are at least two numerical cols
    if len(numerical_cols) < 2:
        raise ValueError("Not enough numerical columns for analysis / visualization.")
    
    num1 = numerical_cols[0]
    num2 = numerical_cols[1]
    
    # Basic Analysis
    grouped = basic_analysis(df_clean, categorical_col, numerical_cols)
    
    # Visualizations
    # If your dataset has a date/time column, you can pass it to visualize; else leave as None
    time_col = 'OrderDate' if 'OrderDate' in df_clean.columns else None
    visualize(df_clean, categorical_col, num1, num2, time_col=time_col)

if __name__ == "__main__":
    main()
