import requests
import pandas as pd
import json

# API-url'er
url_all_schools = "https://data-nsr.udir.no/v4/enheter"
base_url_info_schools = "https://data-nsr.udir.no/v4/enhet/"

# Hent alle privatskole-organisasjonsnumre
all_data = []
try:  
    first_response = requests.get(url_all_schools)
    start_side = first_response.json()["Sidenummer"]
    pages_total = first_response.json()["AntallSider"]
    for i in range(start_side, pages_total + 1):
        response_page = requests.get(url_all_schools, params={"Sidenummer":i})
        response_page.raise_for_status()
        data = response_page.json()
        all_data.append(data["EnhetListe"])
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")

all_data_flat = [item for sublist in all_data for item in sublist]
df = pd.DataFrame(all_data_flat)

# Lag ulike dataframes basert på hva som skal filtreres #todo: flytt filtreringen etter at jeg henter koorinater og utvid koordinatkoden til å også hente ut andre ting som f.eks privatskolelovgodkjenning
privatskoler_vgs = df[(df["ErVideregaaendeSkole"] == True) & (df["ErPrivatskole"] == True) & (df["ErAktiv"] == True)]
offentlige_skoler_vgs = df[(df["ErVideregaaendeSkole"] == True) & (df["ErPrivatskole"] == False) & (df["ErAktiv"] == True)]
nedlagte_privatskoler_vgs = df[(df["ErVideregaaendeSkole"] == True) & (df["ErPrivatskole"] == True) & (df["ErAktiv"] == False)]
nedlagte_offentlige_skoler_vgs = df[(df["ErVideregaaendeSkole"] == True) & (df["ErPrivatskole"] == False) & (df["ErAktiv"] == False)]
# Nedlagte offentlige skoler og nye privatskoler i samme kart - ikke brukt disse ennå
private_grunnskoler = df[(df["ErGrunnskole"] == True) & (df["ErPrivatskole"] == True) & (df["ErAktiv"] == True)]
offentlige_grunnskoler = df[(df["ErGrunnskole"] == True) & (df["ErPrivatskole"] == False) & (df["ErAktiv"] == True)]

# Hent ut koordinatene til skolene via organisasjonsnummer - gjør denne om til generell funksjon som henter utfra df-ene over og gjør om til csv

def get_coordinates(base_url_info_schools: str, filtered_df: pd.DataFrame, new_file_name: str) -> pd.DataFrame:
    res = pd.DataFrame(columns=["Navn", "Breddegrad", "Lengdegrad", "Organisasjonsnummer"])
    count = 0
    for school_id in filtered_df.loc[:, "Organisasjonsnummer"]:
        try:
            response_school = requests.get(base_url_info_schools + str(school_id))
            #print(f"Response Status Code: {response_school.status_code}")
            response_school.raise_for_status()  # Raise an error for bad status codes
            data = response_school.json()
            koordinater = data.get("Koordinat")
            if koordinater is not None:
                lengdegrad = koordinater.get("Lengdegrad")
                breddegrad = koordinater.get("Breddegrad")
            else:
                lengdegrad = 0
                breddegrad = 0
            res = pd.concat([res, pd.DataFrame({"Navn": [data.get("Navn")], "Breddegrad": [breddegrad], "Lengdegrad": [lengdegrad], "Organisasjonsnummer": [school_id]})], ignore_index=True)
            count += 1
            print(f"La til skole nummer {count} av {len(filtered_df)}")
        except requests.exceptions.RequestException as e:
            print(f"An error occurred while fetching school info: {e}")
    res = res.sort_values(by="Navn")
    res.to_csv(new_file_name, index=False)
    return res


#get_coordinates(base_url_info_schools, privatskoler_vgs, "privatskoler_vgs.csv")         
#get_coordinates(base_url_info_schools, private_grunnskoler, "private_grunnskoler.csv")     
get_coordinates(base_url_info_schools, offentlige_skoler_vgs, "offentlige_vgs.csv")
#get_coordinates(base_url_info_schools, offentlige_grunnskoler, "offentlige_grunnskoler.csv")