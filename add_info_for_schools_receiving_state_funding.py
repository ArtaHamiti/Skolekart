import pandas as pd

def add_column_with_state_funding_info(
        state_funded_schools_filename: str,
        state_funded_schools_underlist_filename:
        str, all_schools_filename_str
    ):
    state_funded_schools_df = pd.read_csv(state_funded_schools_filename, comment="#", dtype={"Orgnummer": str})
    print(state_funded_schools_df.columns)
    state_funded_schools_underlist_df = pd.read_csv(state_funded_schools_underlist_filename, comment="#", dtype={"Orgnummer": str})
    all_schools_df = pd.read_csv(all_schools_filename_str, comment="#", dtype={"Organisasjonsnummer": str})

    state_funded_org_numbers = set(state_funded_schools_df["Orgnummer"].dropna().str.strip()).union(set(state_funded_schools_underlist_df["Orgnummer"].dropna().str.strip()))
    all_schools_df["Organisasjonsnummer"] = all_schools_df["Organisasjonsnummer"].dropna().str.strip()


    all_schools_df["MottarStatstilskudd"] = all_schools_df["Organisasjonsnummer"].isin(state_funded_org_numbers)
    all_schools_df.to_csv("test_privatskolefiltrering.csv")

add_column_with_state_funding_info("alle_privatskoler_godkjente_etter_privatskoleloven_per_2025.csv", "underenheter_privatskoler_per_2025.csv", "alle_skoler_06122026_1102.csv")