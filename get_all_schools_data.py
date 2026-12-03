import requests
import pandas as pd

# API-url'er
base_url_all_schools = "https://data-nsr.udir.no/v4/enheter"
base_url_info_per_school = "https://data-nsr.udir.no/v4/enhet/"

# Hent alle organisasjonsnummerene for alle skolene
all_org_numbers = []
try:  
    first_response = requests.get(base_url_all_schools)
    start_side = first_response.json()["Sidenummer"]
    pages_total = first_response.json()["AntallSider"]
    for i in range(start_side, pages_total + 1):
        response_page = requests.get(base_url_all_schools, params={"Sidenummer":i})
        response_page.raise_for_status()
        data = response_page.json()
        for dictionary in data["EnhetListe"]:
            all_org_numbers.append(dictionary["Organisasjonsnummer"])
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
all_org_numbers_df = pd.DataFrame([item for item in all_org_numbers])

# Hjelpefunksjon som henter ut verdien til en gitt nøkkel fra et JSON-objekt, uavhengig av hvor dypt den ligger i strukturen
_NOT_FOUND = object()
def get_json_value_using_key(json_object, key: str):
    if isinstance(json_object, dict):
        if key in json_object:
            return json_object.get(key)
        else:
            for unit in json_object.values():
                result = get_json_value_using_key(unit, key)
                if result is not _NOT_FOUND:
                    return result
    elif isinstance(json_object, list):
        for item in json_object: 
            result = get_json_value_using_key(item, key)
            if result is not _NOT_FOUND:
                return result
    return _NOT_FOUND

# Funksjon som henter ut ønsket informasjon for hver skole basert på organisasjonsnummeret
def get_chosen_info(base_url_info_per_school: str, df: pd.DataFrame) -> pd.DataFrame:
    chosen_columns = ["Navn", "Organisasjonsnummer", "Breddegrad", "Lengdegrad", "Fylkesnummer", "ErAktiv", "UtgaattDato", "ErSkole", "ErPrivatskole", "ErVideregaaendeSkole", "ErGrunnskole", "ErOffentligSkole", "ErSpesialskole", "Godkjenningslov", "Elevtall", "AntallAnsatte", "OppstartsEllerStiftelsesdato"]
    res = pd.DataFrame(columns=chosen_columns)
    count = 0
    length = len(df)
    for school_org_number in df[0]:
        school_dict = {}
        try:
            response_school = requests.get(base_url_info_per_school + str(school_org_number))
            response_school.raise_for_status()  # Raise an error for bad status codes
            data = response_school.json()
            for column in chosen_columns:
                result = get_json_value_using_key(data, column)
                if result is not _NOT_FOUND:
                    school_dict[column] = result
                else:
                    school_dict[column] = None  # Use None for missing values
            res = pd.concat([res, pd.DataFrame([school_dict])], ignore_index=True)
            count += 1
            print(f"La til skole nummer {count} av {length}")
        except requests.exceptions.RequestException as e:
            print(f"An error occurred while fetching school info: {e}")
    res = res.sort_values(by="Navn")
    return res

all_schools_df = get_chosen_info(base_url_info_per_school, all_org_numbers_df)
all_schools_df.to_csv("all_schools.csv", index=False, header=False)

# todo: nå gjør koden at jeg må hente alle 18k skoler flrst og så filtrere. Det tar lang tid å hente alle skolene med get chosen info., kanskje grov-filtrere i første request, f.eks. med parametere som "ErAktiv" og "ErSkole" for å hente færre skoler. Da kan jeg filtrere ned til de skolene jeg faktisk vil ha info om, og så hente info om dem.?



