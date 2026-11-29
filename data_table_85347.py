import pandas as pd

def read_emission_file(filename):
    '''
    Reads file which contains data on hazardous gas emissions recorded in traffic.
    @filename -- file to be read
    Output is a dataframe containing numbers on emission of various gases and chemicals.
    '''
    file = pd.read_csv(filename, sep = ";", skipinitialspace = True)
    df = pd.DataFrame()
    df["vehicle_type"] = file["Voertuigtype"]
    df["period"] = file["Perioden"]
    df["CO2"] = file["KooldioxideCO2_1"]
    df["N2O"] = file["DistikstofoxideN2O_2"]
    df["CH4"] = file["MethaanCH4_3"]
    df["CO"] = file["KoolmonoxideCO_4"]
    df["Organic Carbon (OC)"] = file["NMVOS_5"]
    df["NOx"] = file["StikstofoxidenNOx_6"]
    df["Elemental Carbon (EC)"] = file["RoetElementalCarbon_7"]
    df["Fine chemicals"] = file["PM10TotaalFijnStof_8"] + file["PM25TotaalFijnStof_11"]
    df["NH3"] = file["AmmoniakNH3_14"]
    df["SO2"] = file["ZwaveldioxideSO2_15"]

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

def cleanup_emission_data(df):
    '''
    Cleans up dates column and gives a new dtype.
    @df -- dataframe from read_emission_file function
    Output is a new dataframe.
    '''
    df = df.copy()

    years_str = df["period"].astype(str).str.replace("JJ00", "", regex = False)
    df["period"] = pd.to_numeric(years_str, errors = "coerce")

    return df

data = read_emission_file("85347NED_TypedDataSet_20261122154933.csv")
clean = cleanup_emission_data(data)
print(clean.head())
get_data_info(clean)
