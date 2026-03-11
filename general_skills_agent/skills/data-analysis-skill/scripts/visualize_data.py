import pandas as pd
import matplotlib.pyplot as plt
import sys
import os

def visualize_data(file_path, x_col, y_col, plot_type='line', output_file='plot.png'):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    try:
        df = pd.read_csv(file_path)
        plt.figure(figsize=(10, 6))
        
        if plot_type == 'line':
            plt.plot(df[x_col], df[y_col])
        elif plot_type == 'scatter':
            plt.scatter(df[x_col], df[y_col])
        elif plot_type == 'bar':
            plt.bar(df[x_col], df[y_col])
        else:
            print(f"Error: Unsupported plot type '{plot_type}'")
            return

        plt.xlabel(x_col)
        plt.ylabel(y_col)
        plt.title(f"{plot_type.capitalize()} Plot of {y_col} vs {x_col}")
        plt.grid(True)
        plt.savefig(output_file)
        print(f"Success: Plot saved to {output_file}")
    except Exception as e:
        print(f"Error generating plot: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python visualize_data.py <file_path> <x_column> <y_column> [plot_type] [output_file]")
    else:
        file_path = sys.argv[1]
        x_col = sys.argv[2]
        y_col = sys.argv[3]
        plot_type = sys.argv[4] if len(sys.argv) > 4 else 'line'
        output_file = sys.argv[5] if len(sys.argv) > 5 else 'plot.png'
        visualize_data(file_path, x_col, y_col, plot_type, output_file)
