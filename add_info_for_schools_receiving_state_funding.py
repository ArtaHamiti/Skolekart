import pandas as pd
from datetime import datetime

# Dagens dato og klokkeslett
dato = datetime.now().strftime("%d%m%Y_%H%M")

# Legg til en kolonne i alle_skoler_df-en med informasjon om skolen mottar statsstøtte
def add_column_with_state_funding_info(
        state_funded_schools_filename: str,
        sub_unities_state_funded_schools_df: pd.DataFrame,
        all_schools_df: pd.DataFrame,
        make_csv: bool = True,
    ):
    state_funded_schools_df = pd.read_csv(state_funded_schools_filename, comment="#", dtype={"Orgnummer": str})

    state_funded_org_numbers = set(state_funded_schools_df["Orgnummer"].dropna().str.strip()).union(set(sub_unities_state_funded_schools_df["Orgnummer"].dropna().str.strip()))
    all_schools_df["Organisasjonsnummer"] = all_schools_df["Organisasjonsnummer"].dropna().str.strip()


    all_schools_df["GodkjentEtterLovenIfølgeUdir"] = all_schools_df["Organisasjonsnummer"].isin(state_funded_org_numbers)
    if make_csv:
        all_schools_df.to_csv(f"alle_skoler_med_privatskolelovkolonne{dato}.csv", index=False)
    return all_schools_df

# Funksjon som lar oss dobbeltsjekke manuelt de skolene som ikke får statsstøtte. Hvis jeg ikke kommer til å få oppdatert privatskoleliste så ofte burde jeg legge til mulighet for funksjon her som oppdaterer "fasitlisten" med svarene vi gir som input her
def double_check_private_schools_without_funding_manually(all_schools_filename: str, make_csv: bool = True):
    all_schools_df = pd.read_csv(all_schools_filename, comment="#", dtype={"Organisasjonsnummer": str})
    private_schools_without_funding_df = all_schools_df[(all_schools_df["ErPrivatskole"] == True) & (all_schools_df["GodkjentEtterLovenIfølgeUdir"] == False)]
    for school in private_schools_without_funding_df.itertuples():
        i = input(f"Er {school.Navn} godkjent etter loven? (j/n): ")
        if i.lower() == "j":
            all_schools_df.loc[all_schools_df["Organisasjonsnummer"] == school.Organisasjonsnummer, "GodkjentEtterLovenIfølgeUdir"] = True
            print(f"Endret til 'True'")
        else:
            print(f"Forblir 'False'")
    if make_csv:
        all_schools_df.to_csv(all_schools_filename, index=False)
    return all_schools_df


if __name__ == "__main__":
    pass