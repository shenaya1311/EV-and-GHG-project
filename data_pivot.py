import pandas as pd
import sys
import csv

def row_to_column(filename):
    '''
    Turns values(years) in column (Period) row into columns by pivoting.
    @filename -- file to read and turn into pivoted df
    Returns DataFrame.
    '''
    df = pd.read_csv(filename, sep = ",", skipinitialspace = True)
    cols = [col for col in df.columns if col not in {"period"}]

    pivoted = df.pivot(index = cols, columns = "period", values = "year")

    return pivoted

if len(sys.argv) > 2:
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    data = row_to_column(input_file)
    data.to_csv(output_file)

    print(f"Saved to {output_file}")
else:
    print(f"Failed to save. Provide CSV filename: python data_table_86361.py name-of-output-file.csv")
