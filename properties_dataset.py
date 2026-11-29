import pandas as pd

def read_metadata(filename, keyword, sep):
    '''
    Open and read file only where keyword is found.
    @filename -- file to read
    @keyword -- row should start with this keyword
    @sep -- column delimiter
    Return dataframe.
    '''
    line_num = None
    try:
        with open(filename, mode ='r') as file:
            for num, line in enumerate(file):
                cleaned = line.strip().strip('"')
                if cleaned == keyword:
                    line_num = num
                    break

        if line_num is None:
            print(f"Keyword {keyword} not found in {filename}")
            return None

        df = pd.read_csv(filename, sep = sep, skiprows = line_num + 1, skipinitialspace = True)
        return df

    except Exception as e:
        print(f"File not read {filename}, {e}")
        return None

table_85347 = read_metadata("85347NED_metadata_20261122154322.csv", keyword = "DataProperties", sep = ";")
