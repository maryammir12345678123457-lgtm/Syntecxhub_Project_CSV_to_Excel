import pandas as pd
import sys
import os

# Check command-line arguments
if len(sys.argv) != 3:
    print("Usage: python converter.py input.csv output.xlsx")
    sys.exit()

input_csv = sys.argv[1]
output_excel = sys.argv[2]

# Check if CSV file exists
if not os.path.exists(input_csv):
    print("Error: CSV file not found.")
    sys.exit()

try:
    # Read CSV file
    data = pd.read_csv(input_csv)

    # Convert to Excel
    data.to_excel(output_excel, index=False)

    print("CSV file successfully converted to Excel!")

except Exception as e:
    print("Something went wrong:", e)
