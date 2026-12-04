import pandas as pd
import sys
import csv

def read_bio_data(filename):
    '''
    Reads file containing data on reduction of consumption and emission of hazardous chemicals by renewable energy.
    @filename -- file to be read (default sep = ";")
    Output is a dataframe.
    '''
    file = pd.read_csv(filename, sep = ";", skipinitialspace = True)

    df = pd.DataFrame()
    df["period"] = file["Perioden"]
    df["fossil fuel consumption"] = file["VermedenVerbruik_1"]
    df["relative fossil fuel"] = file["VermedenVerbruikRelatief_2"]
    df["CO2 emission"] = file["VermedenEmissie_3"]
    df["relative CO2 emission"] = file["VermedenEmissieRelatief_4"]
    df["type of (bio)energy"] = file["BronTechniek"].astype(str).str.strip()
    df["energy application"] = "Transport"

    return df

def get_data_info(df):
    '''
    Gives information on the data read from read_EV_table function.
    @df -- dataframe
    '''
    print(df.shape)
    print()
    print(df.info())
    print()
    print(df.describe())
    print()
    print(df.isna().sum())

def cleanup_bio_data(df):
    '''
    Removes rows with missing values and changes the "period" column to the correct values and dtype.
    @df -- dataframe obtained from get_bio_data function
    Output is a new dataframe.
    '''
    df = df.copy()

    # drop all rows if >=4 columns contain NaN values
    cleaned = df.dropna(thresh = 4)

    # remove JJ00 from years
    years_str = cleaned["period"].astype(str).str.replace("JJ00", "", regex = False).str.strip()
    cleaned["period"] = pd.to_numeric(years_str, errors = "coerce")

    return cleaned

data = read_bio_data("84918NED_TypedDataSet_20261122155252.csv")
clean = cleanup_bio_data(data)

if len(sys.argv) > 2:
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # merge input_file based on column
    df_input = pd.read_csv(input_file, sep = ";", skipinitialspace = True)
    df_input["Key"] = df_input["Key"].astype(str).str.strip()
    df_input["Title"] = df_input["Title"].astype(str).str.strip()
    merged = clean.merge(df_input[["Key", "Title"]], left_on = "type of (bio)energy", right_on = "Key", how = "left")
    merged = merged.rename(columns = {"Title": "category"}).drop(columns = "Key")
    merged.to_csv(output_file, quoting = csv.QUOTE_NONNUMERIC)
    print(f"Saved to {output_file}")
else:
    print(f"Failed to save. Provide CSV filename: python data_table_84918.py name-of-output-file.csv")
