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

# Trengs denne lenger?
def make_missing_schools_csv(all_schools_csv: str) -> None:
    all_schools_df = pd.read_csv(all_schools_csv, sep=",")
    schools_with_missing_coordinates = all_schools_df[
        (all_schools_df[["Lengdegrad", "Breddegrad"]].any(axis=1) == 0)
        | (all_schools_df[["Lengdegrad", "Breddegrad"]].isna().any(axis=1))
    ]
    schools_with_missing_coordinates.to_csv(f"skoler_som_mangler_koordinater_{datetime.now().strftime("%d%m%Y_%H%M")}.csv", index=False)

# Vis info om skoler som mangler koordinater
def print_info_about_schools_missing_coordinates(csv_file: str) -> None:
    df = pd.read_csv(csv_file)
    print("Antall skoler uten koordinater: ", len(df))
    print("     hvorav antall aktive: ", len(df[df["ErAktiv"] == True]))
    aktive_df = df[df["ErAktiv"] == True]
    print("Et utvalg av de aktive: ", aktive_df[:20])

#dato = "06122026_1102"

#fill_coordinates_for_schools_missing_it("privatskoler_vgs_med_manuell_fiks_og_organisasjonsnummer.csv", "skoler_som_mangler_koordinater_under_oppdatering_copy.csv")
#fill_coordinates_for_schools_missing_it("skoler_som_mangler_koordinater_under_oppdatering.csv", f"alle_skoler_{dato}.csv")

#make_missing_schools_csv(f"alle_skoler_{dato}.csv")

#filename = "skoler_som_mangler_koordinater_06122026_1843.csv"
#print_info_about_schools_missing_coordinates(filename)