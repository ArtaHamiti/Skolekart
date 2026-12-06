import numpy as np
import pandas as pd


def filter_private_schools(
    private_schools_csv, list_csv1, filter_csv2, output_csv_file_name
):
    all_orgs = pd.read_csv(list_csv1, comment="#")["Orgnummer"].astype(str).tolist()
    private_schools_df = pd.read_csv(private_schools_csv, comment="#")
    filter_df = pd.read_csv(filter_csv2, comment="#")
    for orgnr in filter_df["Orgnummer"]:
        all_orgs.append(orgnr)

    filter_org_numbers = set(all_orgs)
    added_schools = pd.DataFrame()
    left_out_schools = pd.DataFrame()
    for _, school_row in private_schools_df.iterrows():
        school_orgnr = str(school_row["Organisasjonsnummer"]).strip()
        school_name = school_row["Navn"]
        if school_orgnr in filter_org_numbers:
            added_schools = pd.concat(
                [added_schools, school_row.to_frame().T], ignore_index=True
            )
        else:
            i = input(
                f"{school_name} med orgnr: {school_orgnr} er ikke i listen. Ta med? (j/n) "
            )
            if i.lower() == "j":
                added_schools = pd.concat(
                    [added_schools, school_row.to_frame().T], ignore_index=True
                )
                print(f"Tatt med!")
            else:
                left_out_schools = pd.concat(
                    [left_out_schools, school_row.to_frame().T], ignore_index=True
                )
                print(f"Utelatt!")
    added_schools.to_csv(output_csv_file_name, index=False)
    print("Skoler som ikke kom med med:", left_out_schools)


dato = "04122026_1306"
filter_private_schools(
    f"aktive_private_grunnskoler_{dato}.csv",
    "underenheter_privatskoler_per_2025.csv",
    "alle_privatskoler_godkjente_etter_privatskoleloven_per_2025.csv",
    f"aktive_private_grunnskoler_filtrert_med_privatskoleliste{dato}.csv",
)
