---
name: data-analysis-skill
description: Analyze structured data or CSV content and provide insights using Python scripts.
allowed-tools: python_executor
---

## Data Analysis Skill

Use this skill when the user provides data (e.g., CSV, JSON) and asks for analysis,
summarization, or specific insights. This skill provides a set of Python scripts for
automated data processing and visualization.

### Tools and Scripts
This skill utilizes the `python_executor` tool to run the following scripts located in `scripts/`:

1.  **`analyze_csv.py`**: Performs basic analysis on a CSV file, providing row/column counts, data types, head, and descriptive statistics.
    *   Usage: `python scripts/analyze_csv.py <file_path>`
2.  **`visualize_data.py`**: Generates line, scatter, or bar plots and saves them as images.
    *   Usage: `python scripts/visualize_data.py <file_path> <x_column> <y_column> [plot_type] [output_file]`
3.  **`data_cleaner.py`**: Automatically cleans data by removing duplicates, missing values, or filling them with a default value.
    *   Usage: `python scripts/data_cleaner.py <file_path> [output_file] [drop_na: true/false] [fill_na_value] [drop_duplicates: true/false]`

### Steps
1.  **Understand the data**: Identify the source and format of the data provided.
2.  **Inspect the data**: Use `scripts/analyze_csv.py` via the `python_executor` tool to get an overview of the data structure.
3.  **Perform analysis**: Write custom Python code and execute it using `python_executor` if the pre-built scripts do not cover the user's requirements.
4.  **Visualize results**: Use `scripts/visualize_data.py` to create relevant charts for visual insights.
5.  **Synthesize and Report**: Summarize the findings, highlighting key trends, anomalies, or metrics.

### Examples

#### Basic CSV Summary
```python
# Code to run with python_executor
import subprocess
import sys
result = subprocess.run([sys.executable, "scripts/analyze_csv.py", "data.csv"], capture_output=True, text=True)
print(result.stdout)
```

#### Custom Data Processing
```python
# Code to run with python_executor
import pandas as pd
df = pd.read_csv("data.csv")
# Filter data where price > 100
filtered_df = df[df['price'] > 100]
print(filtered_df.describe())
```

### Reference Materials
See the technical reference in [REFERENCE.md](references/REFERENCE.md) for more advanced usage and data cleaning techniques.
