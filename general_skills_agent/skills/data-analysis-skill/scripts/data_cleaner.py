import pandas as pd
import sys
import os

def clean_data(file_path, output_file='cleaned_data.csv', drop_na=True, fill_na=None, drop_duplicates=True):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    try:
        df = pd.read_csv(file_path)
        original_rows = len(df)
        
        if drop_duplicates:
            df = df.drop_duplicates()
            print(f"Removed {original_rows - len(df)} duplicate rows.")
            original_rows = len(df)
            
        if drop_na:
            df = df.dropna()
            print(f"Removed {original_rows - len(df)} rows with missing values.")
        elif fill_na is not None:
            df = df.fillna(fill_na)
            print(f"Filled missing values with {fill_na}.")

        df.to_csv(output_file, index=False)
        print(f"Success: Cleaned data saved to {output_file}")
    except Exception as e:
        print(f"Error cleaning data: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python data_cleaner.py <file_path> [output_file] [drop_na: true/false] [fill_na_value] [drop_duplicates: true/false]")
    else:
        file_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else 'cleaned_data.csv'
        drop_na = sys.argv[3].lower() == 'true' if len(sys.argv) > 3 else True
        fill_na = sys.argv[4] if len(sys.argv) > 4 else None
        drop_duplicates = sys.argv[5].lower() == 'true' if len(sys.argv) > 5 else True
        
        clean_data(file_path, output_file, drop_na, fill_na, drop_duplicates)
