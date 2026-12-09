import pandas as pd

def add_column_with_state_funding_info(
        state_funded_schools_filename: str,
        state_funded_schools_underlist_filename:
        str, all_schools_filename_str
    ):
    state_funded_schools_df = pd.read_csv(state_funded_schools_filename, comment="#", dtype={"Orgnummer": str})
    state_funded_schools_underlist_df = pd.read_csv(state_funded_schools_underlist_filename, comment="#", dtype={"Orgnummer": str})
    all_schools_df = pd.read_csv(all_schools_filename_str, comment="#", dtype={"Organisasjonsnummer": str})

    state_funded_org_numbers = set(state_funded_schools_df["Orgnummer"].dropna().str.strip()).union(set(state_funded_schools_underlist_df["Orgnummer"].dropna().str.strip()))
    all_schools_df["Organisasjonsnummer"] = all_schools_df["Organisasjonsnummer"].dropna().str.strip()


    all_schools_df["MottarStatstilskudd"] = all_schools_df["Organisasjonsnummer"].isin(state_funded_org_numbers)
    all_schools_df.to_csv("test_privatskolefiltrering.csv", index=False)

add_column_with_state_funding_info("alle_privatskoler_godkjente_etter_privatskoleloven_per_2025.csv", "underenheter_privatskoler_per_2025.csv", "alle_skoler_06122026_1102.csv")


# Funksjon som lar oss dobbeltsjekke manuelt de skolene som ikke får statsstøtte. Hvis jeg ikke kommer til å få oppdatert privatskoleliste så ofte burde jeg legge til mulighet for funksjon her som oppdaterer "fasitlisten" med svarene vi gir som input her
def double_check_private_schools_without_funding_manually(all_schools_filename: str):
    all_schools_df = pd.read_csv(all_schools_filename, comment="#", dtype={"Organisasjonsnummer": str})
    private_schools_without_funding_df = all_schools_df[(all_schools_df["ErPrivatskole"] == True) & (all_schools_df["MottarStatstilskudd"] == False)]
    for school in private_schools_without_funding_df.itertuples():
        i = input(f"Mottar {school.Navn} statstilskudd? (j/n): ")
        if i.lower() == "j":
            all_schools_df.loc[all_schools_df["Organisasjonsnummer"] == school.Organisasjonsnummer, "MottarStatstilskudd"] = True
            print(f"{school.Navn} sin status for 'MottarStatstilskudd' er endret til 'True'")
        else:
            print(f"{school.Navn} sin status for 'MottarStatstilskudd' forblir 'False'")
    all_schools_df.to_csv(all_schools_filename, index=False)

double_check_private_schools_without_funding_manually("test_privatskolefiltrering.csv")
