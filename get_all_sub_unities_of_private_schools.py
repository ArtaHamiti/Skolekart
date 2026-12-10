import pandas as pd
import requests

def get_all_sub_unities_of_private_schools(private_schools_filename, make_csv: bool = True) -> pd.DataFrame:
    sub_unity_list = []
    count = 0
    file = pd.read_csv(private_schools_filename)
    for overordnet_orgnr in file["Orgnummer"]:
        count += 1
        print(
            f"Henter underenheter for orgnr: {overordnet_orgnr}, nr: {count} av {len(file)}"
        )
        brønnøysund_api_url = f"https://data.brreg.no/enhetsregisteret/api/underenheter?overordnetEnhet={overordnet_orgnr}"
        r = requests.get(brønnøysund_api_url)
        if r.status_code != 200:
            print(
                f"Feil ved henting av data for orgnr {overordnet_orgnr}: {r.status_code}"
            )
            continue
        data = r.json()
        for unity in data.get("_embedded", {}).get("underenheter", []):
            sub_unity_list.append(unity["organisasjonsnummer"])
    res = pd.DataFrame(sub_unity_list, columns=["Orgnummer"])
    if make_csv:
        res.to_csv("underenheter_" + private_schools_filename, index=False)
    return res

if __name__ == "__main__":
    get_all_sub_unities_of_private_schools("private_skoler_godkjent_etter_loven_fra_Udir_110122026.csv")