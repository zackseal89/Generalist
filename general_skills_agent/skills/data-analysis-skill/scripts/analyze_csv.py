import pandas as pd
import sys
import os

def analyze_csv(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    try:
        df = pd.read_csv(file_path)
        print(f"--- Analysis for {file_path} ---")
        print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
        print("\n--- Column Info ---")
        print(df.info())
        print("\n--- First 5 Rows ---")
        print(df.head())
        print("\n--- Summary Statistics ---")
        print(df.describe())
    except Exception as e:
        print(f"Error analyzing CSV: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_csv.py <file_path>")
    else:
        analyze_csv(sys.argv[1])
