import requests
import pandas as pd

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



# Filtrer for ulike skoler
alle_organisasjonsnummere_df = pd.read_csv("all_schools.csv", header=None)
alle_skoler_df = get_chosen_info("https://data-nsr.udir.no/v4/enhet/", alle_organisasjonsnummere_df)
'''
# Aktive skoler
aktive_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == True]
# Videregående skoler
aktive_vgs_df = aktive_skoler_df[(aktive_skoler_df["ErVideregaaendeSkole"] == True)]
aktive_private_vgs_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == True)]
aktive_offentlige_skoler_vgs_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == False)]
# Grunnskoler
aktive_grunnskoler_df = aktive_skoler_df[(aktive_skoler_df["ErGrunnskole"] == True)]
aktive_private_grunnskoler_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == True)]
aktive_offentlige_grunnskoler_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == False)]

# Nedlagte skoler
nedlagte_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == False]
# Videregående skoler
nedlagte_vgs_df = nedlagte_skoler_df[(nedlagte_skoler_df["ErVideregaaendeSkole"] == True)]
nedlagte_privatskoler_vgs_df = nedlagte_vgs_df[(nedlagte_vgs_df["ErPrivatskole"] == True)]
nedlagte_offentlige_skoler_vgs_df = nedlagte_vgs_df[(nedlagte_vgs_df["ErPrivatskole"] == False)]
# Grunnskoler
nedlagte_grunnskoler_df = nedlagte_skoler_df[(nedlagte_skoler_df["ErGrunnskole"] == True)]
nedlagte_private_grunnskoler_df = nedlagte_grunnskoler_df[(nedlagte_grunnskoler_df["ErPrivatskole"] == True)]
nedlagte_offentlige_grunnskoler_df = nedlagte_grunnskoler_df[(nedlagte_grunnskoler_df["ErPrivatskole"] == False)]
'''

print(alle_skoler_df[:10])
#print(aktive_private_vgs_df[:10])

#get_coordinates(base_url_info_per_school, privatskoler_vgs, "privatskoler_vgs.csv")         
#get_coordinates(base_url_info_per_school, private_grunnskoler, "private_grunnskoler.csv")     
#get_coordinates(base_url_info_per_school, offentlige_skoler_vgs, "offentlige_vgs.csv")
#get_coordinates(base_url_info_per_school, offentlige_grunnskoler, "offentlige_grunnskoler.csv")