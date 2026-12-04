import pandas as pd
import sys

def read_EV_table(filename):
    '''
    Reads file which contains data on Electric Vehicles and turns it into a DataFrame.
    @filename -- file to be read
    '''
    file = pd.read_csv(filename, sep = ";")
    df = pd.DataFrame()
    df["vehicle_sort"] = file["Voertuigkenmerken"]
    df["period"] = file["Perioden"]
    df["vehicle1"] = file["Personenauto_2"]
    df["vehicle2"] = file["Camper_13"]

    return df

def get_data_info(df):
    '''
    Gives information on the data read from read_EV_table function.
    @ df -- dataframe
    '''
    print(df.shape)
    print()
    print(df.info())
    print()
    print(df.describe())
    print()
    print(df.isna().sum())

def cleanup_data(df):
    '''
    Changes dtypes and adds NaN to missing values; adds together columns vehicle1 and vehicle2 to correctly represent data; separates period column into year columns.
    @df -- dataframe gathered from read_EV_table function
    Output is a new dataframe.
    '''
    df = df.copy()

    years_str = df["period"].astype(str).str.replace("JJ00", "", regex = False).str.strip()
    df["period"] = pd.to_numeric(years_str, errors = "coerce")

    # missing values column [3]
    df["vehicle2"]= df["vehicle2"].fillna(0)

    # combine columns[2 and [3]
    df["total_amount_vehicles"] = df["vehicle1"] + df["vehicle2"]

    df = df.drop(columns = ["vehicle1", "vehicle2"])

    return df

def row_to_column(df):
    '''
    Turns values in row into columns by pivoting.
    '''
    df = df.copy()

    pivot = df.pivot(index = "vehicle_sort", columns = "period", values = "total_amount_vehicles")
    return pivot

data = read_EV_table('86361NED_TypedDataSet_20261122164439.csv')
clean = cleanup_data(data)

if len(sys.argv) > 2:
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # merge input_file based on column
    df_input = pd.read_csv(input_file, sep = ";", skipinitialspace = True)
    df_input["Key"] = df_input["Key"].astype(str).str.strip()
    df_input["Title"] = df_input["Title"].astype(str).str.strip()
    merged = clean.merge(df_input[["Key", "Title"]], left_on = "vehicle_sort", right_on = "Key", how = "left")
    merged = merged.rename(columns = {"Title": "category"}).drop(columns = "Key")
    merged.to_csv(output_file)
    print(f"Saved to {output_file}")
else:
    print(f"Failed to save. Provide CSV filename: python data_table_86361.py name-of-output-file.csv")
