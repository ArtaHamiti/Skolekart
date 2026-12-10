import requests
import pandas as pd
from datetime import datetime

# API-url'er
base_url_all_schools = "https://data-nsr.udir.no/v4/enheter"
base_url_info_per_school = "https://data-nsr.udir.no/v4/enhet/"

# Dagens dato og klokkeslett
dato = datetime.now().strftime("%d%m%Y_%H%M")

# Valgte kolonner som skal hentes ut for hver skole
chosen_columns = [
        "Navn",
        "Organisasjonsnummer",
        "Breddegrad",
        "Lengdegrad",
        "Fylkesnummer",
        "ErSkole",
        "ErAktiv",
        "UtgaattDato",
        "ErPrivatskole",
        "ErVideregaaendeSkole",
        "ErGrunnskole",
        "ErOffentligSkole",
        "ErSpesialskole",
        "Godkjenningslov",
        "Elevtall",
        "AntallAnsatte",
        "OppstartsEllerStiftelsesdato",
    ]

# Hent alle organisasjonsnummerene for alle skolene
def get_all_school_org_numbers(make_csv: bool = True) -> pd.DataFrame:
    all_org_numbers = []
    try:
        first_response = requests.get(base_url_all_schools)
        start_side = first_response.json()["Sidenummer"]
        pages_total = first_response.json()["AntallSider"]
        for i in range(start_side, pages_total + 1):
            response_page = requests.get(base_url_all_schools, params={"Sidenummer": i})
            response_page.raise_for_status()
            data = response_page.json()
            for dictionary in data["EnhetListe"]:
                if (dictionary["ErSkole"] == True) & (
                    (dictionary["ErGrunnskole"] == True)
                    | (dictionary["ErVideregaaendeSkole"] == True)
                ):  # Kun hent organisasjonsnummer for skoler, grunnskoler og vgs
                    all_org_numbers.append(dictionary["Organisasjonsnummer"])
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
    res = pd.DataFrame([item for item in all_org_numbers])
    if make_csv:
        res.to_csv(f"alle_skolers_orgnummer_{dato}.csv", index=False, header=True)
    return res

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
def get_chosen_info_for_each_school(org_numbers_df: pd.DataFrame, make_csv: bool = True) -> pd.DataFrame:
    res = pd.DataFrame(columns=chosen_columns)
    count = 0
    length = len(org_numbers_df)
    for school_org_number in org_numbers_df[0]:
        school_dict = {}
        try:
            response_school = requests.get(
                base_url_info_per_school + str(school_org_number)
            )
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
    if make_csv:
        res.to_csv(f"alle_skoler_{dato}.csv", index=False, header=True)
    return res

#def check_basic_things_about_schools(all_schools_df: pd.DataFrame) -> None:

if __name__ == "__main__":
    pass