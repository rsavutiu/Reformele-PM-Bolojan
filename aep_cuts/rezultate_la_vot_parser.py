import os
import json
import requests
import time

from aep_cuts.gov_cutbacks_data import replace_romanian_chars

PARTY = 'party'
WINNER = 'winner'
ID = 'id'
SHORTNAME = 'shortName'

# "Rezultate vot" API Query constants
LOCALITY_ID_KEY = 'LocalityId'
COUNTY_ID_KEY = 'CountyId'
BALLOT_ID_KEY = 'BallotId'
CURRENT_BALLOT_ID = 114
BALLOT_RESULT_BASE_URL = "https://api.rezultatevot.ro/api/ballot"
COUNTY_WINNERS_BASE_URL = "https://api.rezultatevot.ro/api/winners/localities"
LOCALITY = "locality"

COUNTIES_IDS_FILE = 'counties.json'


def get_counties():
    if os.path.exists(COUNTIES_IDS_FILE):
        return json.load(open(COUNTIES_IDS_FILE))
    else:
        counties_url = "https://api.rezultatevot.ro/api/counties?BallotId=114"
        request = requests.get(counties_url)
        if request.status_code == 200:
            raw_data = request.json()
            result = {}
            for countyy in raw_data:
                county_id = countyy['id']
                county_name = countyy['name'].upper()
                result[county_name] = county_id
            with open('counties.json', 'w') as outfile:
                json.dump(result, outfile)
            return result
        else:
            return None
        # endif
    # endif


def get_localities(county_id, county_name):
    localities_filename = 'localities_{0}_{1}.json'.format(county_id, county_name)
    if os.path.exists(localities_filename):
        return json.load(open(localities_filename))
    else:
        localities_url = "https://api.rezultatevot.ro/api/localities"
        request = requests.get(localities_url, params={BALLOT_ID_KEY: CURRENT_BALLOT_ID, COUNTY_ID_KEY: county_id})
        if request.status_code == 200:
            locality_dict = {}
            for d in request.json():
                locality_id = d['id']
                locality_name = d['name']
                locality_dict[locality_id] = replace_romanian_chars(locality_name)
            with open(localities_filename, 'w') as outfile:
                json.dump(locality_dict, outfile)
            return locality_dict
        else:
            return None
        # endif
    # endif


def get_county_winners(counties, debug=False):
    ret = {}
    for county in counties.keys():
        county_filename_by_name = 'county_winners_by_name_{0}.json'.format(county)
        if not os.path.exists(county_filename_by_name):
            county_ret_siruta, county_ret_by_name = [], []
            localities = get_localities(county_id=counties[county], county_name=county)
            if debug: print("Localities for county {0} = {1}".format(county, localities))
            with open(county_filename_by_name, 'w') as county_winner_file_by_name:
                request = requests.get(COUNTY_WINNERS_BASE_URL,
                                       params={
                                           COUNTY_ID_KEY: counties[county],
                                           BALLOT_ID_KEY: CURRENT_BALLOT_ID})
                if request.status_code == 200:
                    for o in request.json():
                        if debug: print(o)
                        locality_id, name = o[ID], o[WINNER]['name']
                        if PARTY in o[WINNER] and 'shortName' in o[WINNER][PARTY]:
                            party = o[WINNER][PARTY][SHORTNAME]
                        else:
                            party = 'Independent'
                        # endif
                        if debug: print(locality_id, party, name)
                        try:
                            locality_name = localities[str(locality_id)]
                        except KeyError:
                            locality_name = localities[locality_id]
                        county_ret_by_name.append({locality_name: {"party": party, "name": name}})
                    # endfor
                    json.dump(county_ret_by_name, county_winner_file_by_name)
                # endif
            # endwith
        # endif
        with open(county_filename_by_name, 'r') as county_winner_file:
            ret[county] = json.load(county_winner_file)
        # endwith
        time.sleep(0.01)
    # endfor
    return ret


def get_ballot_result(county_id, locality_id, debug=False):
    # Create a dictionary for the dynamic parameters
    dynamic_params = {
        "BallotId": CURRENT_BALLOT_ID,
        "Division": LOCALITY,
        COUNTY_ID_KEY: county_id,
        LOCALITY_ID_KEY: locality_id
    }
    # The requests library will automatically combine the existing parameters in the base URL
    # with the new parameters from the 'params' dictionary
    response = requests.get(BALLOT_RESULT_BASE_URL, params=dynamic_params)
    if debug:
        print(response.request.url)
        print(response.json())
    # endif
    if response.status_code == 200:
        return response.json()
    else:
        return None
