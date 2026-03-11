# Data Analysis Technical Reference

This reference guide provides additional details and techniques for data analysis using the `data-analysis-skill`.

## Data Cleaning with Pandas

Common cleaning operations you can perform with `python_executor`:

### Handling Missing Values
```python
import pandas as pd
df = pd.read_csv("data.csv")

# Fill missing values with 0
df_filled = df.fillna(0)

# Drop rows with any missing values
df_dropped = df.dropna()

# Drop rows where a specific column has missing values
df_cleaned = df.dropna(subset=['important_column'])
```

### Type Conversions
```python
# Convert a column to numeric, setting errors to NaN
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Convert a column to datetime
df['date'] = pd.to_datetime(df['date'])
```

### Filtering and Sorting
```python
# Filter rows where value is within a range
filtered_df = df[(df['value'] > 10) & (df['value'] < 100)]

# Sort by multiple columns
sorted_df = df.sort_values(by=['date', 'value'], ascending=[True, False])
```

## Advanced Visualization

You can use `matplotlib` directly within the `python_executor` tool for custom plots:

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
plt.figure(figsize=(12, 8))
plt.hist(df['price'], bins=30, color='skyblue', edgecolor='black')
plt.title('Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.savefig('distribution.png')
```

## Best Practices
1.  **Read and inspect first**: Always start with `scripts/analyze_csv.py` to understand the column types and initial structure.
2.  **Modular scripts**: If a task is complex, consider breaking it into multiple `python_executor` calls.
3.  **Error handling**: Use try-except blocks when performing file operations or data transformations to handle corrupted files or missing columns.
4.  **Save outputs**: When generating visualizations or cleaned datasets, ensure you save them as files (e.g., `.png`, `.csv`) and report the filenames to the user.
