import pandas as pd
import csv
import sys

def find_sections(filename, sections, sep):
    """
    Opens and reads file. Searches through file for key in sections dict and passes corresponding line index as value.
    @filename -- file to read
    @sections -- dictionary containing {section_names}
    Returns dictionary containing {section_names: line_index}
    """
    names = {name.strip().strip('"') for name in sections}
    section_dict = {}

    with open(filename, mode ='r', newline = "") as file:
        read = csv.reader(file, delimiter = sep)
        for index, row in enumerate(read):
            if len(row) == 1:
                name = row[0].strip()
                if name in names and name not in section_dict:
                    section_dict[name] = index

    return section_dict

def read_metadata_to_df(filename, keyword, section, sep):
    '''
    Opens and reads file only if keyword is a section. Gives properties belonging to that section within file.
    @filename -- file to read
    @keyword -- section to parse in file
    @section -- dictionary of {section_names: line_index} found from find_sections function
    @sep -- column delimiter
    Returns Dataframe or None if reading fails.
    '''
    if keyword not in section:
        print(f"Keyword {keyword} not found in section dictionary.")
        return None

    ordered_section = sorted(section.items(), key = lambda item: item[1])
    # separate key and ordered position of of ordered dict
    keys = [key for key, i in ordered_section] # makes separate list of keys
    key_pos = keys.index(keyword)

    start_line = section[keyword] + 1

    # only assign next_key if key_pos is not last value
    if key_pos + 1 < len(keys):
        next_key = keys[key_pos + 1]
        end_line = section[next_key] - 1
    else:
        with open(filename, mode = 'r') as file:
            end_line = sum(1 for row in csv.reader(file, delimiter = sep))

    nrows = end_line - start_line

    try:
        df = pd.read_csv(filename, sep = sep, skiprows = start_line, nrows = nrows, skipinitialspace = True)
        return df

    except Exception as e:
        print(f"File not read {filename}, {e}")
        return None

sections_85347 = find_sections("85347NED_metadata_20261122154322.csv", sections = {"DataProperties", "Voertuigtype", "Perioden"}, sep = ";")
s1_85347 = read_metadata_to_df("85347NED_metadata_20261122154322.csv", keyword = "DataProperties", section = sections_85347, sep = ";", )
s2_85347 = read_metadata_to_df("85347NED_metadata_20261122154322.csv", keyword = "Voertuigtype", section = sections_85347, sep = ";", )

sections_84918 = find_sections("84918NED_metadata_20261122161342.csv", sections = {"DataProperties", "BronTechniek", "Energietoepassingen", "Perioden"}, sep = ";")
s1_84918 = read_metadata_to_df("84918NED_metadata_20261122161342.csv", keyword = "DataProperties", section = sections_84918, sep = ";")
s2_84918 = read_metadata_to_df("84918NED_metadata_20261122161342.csv", keyword = "BronTechniek", section = sections_84918, sep = ";")
s3_84918 = read_metadata_to_df("84918NED_metadata_20261122161342.csv", keyword = "Energietoepassingen", section = sections_84918, sep = ";")
#print(f"Filename: 84918NED_metadata_20261122161342.csv")
#print(s3_84918.tail())

sections_86361 = find_sections("86361NED_metadata_20261122160240.csv", sections = {"DataProperties", "Voertuigkenmerken", "Perioden"}, sep = ";")
s1_86361 = read_metadata_to_df("86361NED_metadata_20261122160240.csv", keyword = "DataProperties", section = sections_86361, sep = ";")
s2_86361 = read_metadata_to_df("86361NED_metadata_20261122160240.csv", keyword = "Voertuigkenmerken", section = sections_86361, sep = ";")
#print(f"Filename: 86361NED_metadata_20261122160240.csv")
#print(table_86361.tail())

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

get_data_info(s2_84918)

# SAVING FILES
# save properties to csv files; change variable for each table
#if len(sys.argv) > 1: # 2 sys.argv for table 85437 and 86361; 3 for table 84918
    #output_file1 = sys.argv[1]
    #output_file2 = sys.argv[2]
    #output_file3 = sys.argv[3]
    #s1_86361.to_csv(output_file1)
    #s2_85347.to_csv(output_file1, sep = ";")
    #s3_84918.to_csv(output_file2, sep = ";", quoting = csv.QUOTE_NONNUMERIC)
    #print(f"Saved to {output_file1}")
#else:
    #print(f"Failed to save. Provide CSV filename: python properties_dataset.py name-of-output-file1.csv name-of-output-file2.csv name-of-output-file3.csv")
