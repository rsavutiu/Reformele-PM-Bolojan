import json
import requests
import os
from thefuzz import fuzz, process

from rezultate_la_vot_parser import (get_counties, get_county_winners, get_ballot_result, get_localities,
                                     COUNTY_ID_KEY, LOCALITY_ID_KEY, BALLOT_RESULT_BASE_URL, COUNTY_WINNERS_BASE_URL)
from gov_cutbacks_data import open_excel, COUNTY_NAME, COD_SIRUTA, LOCALITY_NAME, replace_romanian_chars

def find_key_by_value(my_dict, target_value):
    for key, value in my_dict.items():
        if value == target_value:
            return key

    # If the loop finishes without finding the value,
    # you can return None or raise an error.
    return None

if __name__ == "__main__":
    counties = get_counties()
    if counties is not None:
        print('counties:', counties)
        county_winners = get_county_winners(counties, debug=True)
        print("\nCounties found: {0}".format(counties))
        print("\nCounty winners found: {0}".format(county_winners.keys()))
        print(county_winners['SIBIU'])
        df = open_excel("simulare-uat.xls", county_winners, debug=True)
        # Create a boolean mask where the 'status' column equals 'unknown'
        mask = df['political_party'] == 'unknown'
        # Use the mask to filter the DataFrame
        df_filtered = df[mask]
        for idx, row in df_filtered.iterrows():
            try:
                county_id = counties[replace_romanian_chars(row[COUNTY_NAME])]
                localities = get_localities(county_id=county_id, county_name=row[COUNTY_NAME])
                best_match = process.extractOne(row[LOCALITY_NAME], localities.values(), scorer=fuzz.ratio)
                print (row[LOCALITY_NAME], best_match)
                if best_match[1] >= 70:
                    locality_id = find_key_by_value(localities, best_match[0])
                    res = get_ballot_result(county_id=county_id, locality_id=locality_id, debug=False)
                    candidates = res['results']['candidates']
                    candidate_with_max_votes = max(candidates, key=lambda candidate: candidate['votes'])
                    sir = df_filtered.at[idx, COD_SIRUTA]
                    print('sir:', sir)
                    df.loc[df[COD_SIRUTA] ==  sir, 'political_party'] = candidate_with_max_votes['partyName']
                    df.loc[df[COD_SIRUTA] == sir, 'mayor_name'] = candidate_with_max_votes['name']
                # endif
            except Exception as e:
                print("error for {0}".format(row))
                print(e)
        # endfor
        df.to_csv('my_data.csv')
    # endif
