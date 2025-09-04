import pandas as pd

# XSLX Constants
COD_SIRUTA = 'Codul SIRUTA'
COUNTY_NAME = 'Denumire JUDEȚ'
LOCALITY_NAME = 'Denumire UAT'

def replace_romanian_chars(s):
    return s.replace('ă', 'a').replace('â', 'a')\
                              .replace('Ă', 'A').replace('Â', 'A')\
                              .replace('î', 'i').replace('Î', 'I')\
                              .replace('Ț', 'T').replace('ț', 't') \
                              .replace('Ţ', 'T').replace('Ţ'.lower(), 't') \
                              .replace('Ș', 'S').replace('ș', 's')\
                              .replace('ş', 's').replace('ş'.upper(), 'S')

def open_excel(filename, county_winners, debug=False):
    try:
        # Read the data from the Excel file into a pandas DataFrame
        df = pd.read_excel(filename, sheet_name="Sursă date")
        if debug:
            # Print the DataFrame to see the contents
            print("DataFrame contents:")
            print(df)
            # You can also access a specific column
            # print("\nCod SIRUTA column:")
            # print(df[COD_SIRUTA])
            # Get the number of rows and columns
            print(f"\nShape of the DataFrame: {df.shape} (rows, columns)")
        # endif
        df['political_party'] = 'unknown'
        df['mayor_name'] = 'unknown'
        for index, row in df.iterrows():
            try:
                county = row[COUNTY_NAME]
                l = str(row[LOCALITY_NAME])
                locality_name = replace_romanian_chars(l)
                # print(county, locality_name)
                for a in filter(lambda l: list(l.keys())[0] == locality_name, county_winners[replace_romanian_chars(county).upper()]):
                    dat = list(a.values())[0]
                    df.at[index, 'political_party'] = dat['party']
                    df.at[index, 'mayor_name'] = dat['name']
            except Exception as e:
                print("error for row {0} - {1}".format(row[LOCALITY_NAME], row[COUNTY_NAME]))
                print(e)
        return df
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
