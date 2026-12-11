import pandas as pd
from datetime import datetime

# Dagens dato og klokkeslett
dato = datetime.now().strftime("%d%m%Y_%H%M")

# Fyll inn koordinater in alle_skoler_df-en fra csv-en vi fyller på manuelt
def fill_coordinates_for_schools_missing_it(from_school_list_csv: str, to_school_list_df: pd.DataFrame, make_csv: bool = True) -> pd.DataFrame:
    from_school_list_df = pd.read_csv(from_school_list_csv, comment="#", dtype={"Organisasjonsnummer": str})
    for index, row in from_school_list_df.iterrows():
        mask = (to_school_list_df["Organisasjonsnummer"].str.strip() == (row["Organisasjonsnummer"]).strip())
        if (to_school_list_df.loc[mask, "Breddegrad"].eq(0).all()) | (to_school_list_df.loc[mask, "Lengdegrad"].eq(0).all()):
            to_school_list_df.loc[mask, "Breddegrad"] = row["Breddegrad"]
            to_school_list_df.loc[mask, "Lengdegrad"] = row["Lengdegrad"]
    if make_csv:
        to_school_list_df.to_csv(f"alle_skoler_med_fylte_koordinater_{dato}.csv", index=False)
    return to_school_list_df

df = pd.read_csv("skoler_som_mangler_koordinater_under_oppdatering.csv", comment="#", dtype={"Organisasjonsnummer": str})
print(df)
fill_coordinates_for_schools_missing_it("private_grunnskoler_med_manuell_fiks_og_organisasjonsnummer.csv", df)
