import pandas as pd

# --- 1. Load your data ---
# IMPORTANT: Replace 'my_data.csv' with the name of your file
try:
    df = pd.read_csv('../my_data.csv')
except FileNotFoundError:
    print("Error: The file 'my_data.csv' was not found.")
    print("Please make sure the CSV file is in the same directory as this script.")
    exit()


key_mapping = {
    'Alianța pentru Unirea Românilor': 'AUR',
    'Forumul Democrat al Germanilor din România': 'FDGR',
    'PSD - PUSL': 'PSD-PUSL',
    'Partidul Social Democrat': 'PSD',
    'Partidul Național Liberal': 'PNL'
    # Keys 'E' and 'F' are not in the mapping, so they will be treated as their own group
}

# Create a new column with the unified keys. If a key is not found,
# it will default to the original key.
df['merged_key'] = df['political_party'].map(key_mapping).fillna(df['political_party'])

result_df = df.groupby('merged_key').sum()

print("Final DataFrame with merged and summed rows:")
print(result_df)


# --- 2. Define your columns ---
# IMPORTANT: Replace these with the actual names of your columns
# Make sure the columns contain numerical data
attribute1_col = 'political_party'
attribute2_col = 'Populatia UAT'
result_col = 'Diferență reducere 45% vs. posturi ocupate'

# --- 3. Perform a single groupby and aggregation ---
# Group by the political party and sum both columns
final_df = result_df.groupby(attribute1_col).agg(
    jobs=(result_col, 'sum'),
    population=(attribute2_col, 'sum'),
)

# Reset the index to make the political party a regular column
final_df = final_df.reset_index()

final_df['division'] = (final_df['jobs'] * 1000) / final_df['population']

print("Final DataFrame with all results:")
print(final_df)
final_df.to_csv('../final_results.csv', index=False)