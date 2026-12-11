import requests
import pandas as pd
from datetime import datetime

# Dagens dato og klokkeslett
dato = datetime.now().strftime("%d%m%Y_%H%M")

# Filtrer for ulike typer skoler og lag de respektive csv-filene
def make_filtered_schools_csvs(all_schools_df: pd.DataFrame):
    # Aktive skoler
    active_schools_df = all_schools_df[all_schools_df["ErAktiv"] == True]
    # Videregående skoler
    aktive_vgs_df = active_schools_df[(active_schools_df["ErVideregaaendeSkole"] == True)]
    aktive_private_vgs_godkjent_etter_lov_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == True) & (aktive_vgs_df["GodkjentEtterLovenIfølgeUdir"] == True)]
    aktive_private_vgs_ikke_godkjent_etter_lov_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == True) & (aktive_vgs_df["GodkjentEtterLovenIfølgeUdir"] == False)]

    aktive_private_vgs_godkjent_etter_lov_df.to_csv(f"aktive_private_vgs_godkjent_etter_lov_{dato}.csv", index=False)
    aktive_private_vgs_ikke_godkjent_etter_lov_df.to_csv(f"aktive_private_vgs_ikke_godkjent_etter_lov_{dato}.csv", index=False)

    aktive_offentlige_skoler_vgs_df = aktive_vgs_df[
        (aktive_vgs_df["ErPrivatskole"] == False)
    ]
    aktive_offentlige_skoler_vgs_df.to_csv(f"aktive_offentlige_vgs_{dato}.csv", index=False)

    # Grunnskoler
    aktive_grunnskoler_df = active_schools_df[(active_schools_df["ErGrunnskole"] == True)]
    aktive_private_grunnskoler_godkjent_etter_lov_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == True) & (aktive_grunnskoler_df["GodkjentEtterLovenIfølgeUdir"] == True)]
    aktive_private_grunnskoler_ikke_godkjent_etter_lov_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == True) & (aktive_grunnskoler_df["GodkjentEtterLovenIfølgeUdir"] == False)]

    aktive_private_grunnskoler_godkjent_etter_lov_df.to_csv(f"aktive_private_grunnskoler_godkjent_etter_lov_{dato}.csv", index=False)
    aktive_private_grunnskoler_ikke_godkjent_etter_lov_df.to_csv(f"aktive_private_grunnskoler_ikke_godkjent_etter_lov_{dato}.csv", index=False)

    aktive_offentlige_grunnskoler_df = aktive_grunnskoler_df[
        (aktive_grunnskoler_df["ErPrivatskole"] == False)
    ]
    aktive_offentlige_grunnskoler_df.to_csv(
        f"aktive_offentlige_grunnskoler_{dato}.csv", index=False
    )

    # Nedlagte skoler
    nedlagte_skoler_df = all_schools_df[all_schools_df["ErAktiv"] == False]
    # Videregående skoler
    nedlagte_vgs_df = nedlagte_skoler_df[
        (nedlagte_skoler_df["ErVideregaaendeSkole"] == True)
    ]
    nedlagte_privatskoler_vgs_df = nedlagte_vgs_df[
        (nedlagte_vgs_df["ErPrivatskole"] == True)
    ]
    nedlagte_privatskoler_vgs_df.to_csv(f"nedlagte_private_vgs_{dato}.csv", index=False)
    nedlagte_offentlige_skoler_vgs_df = nedlagte_vgs_df[
        (nedlagte_vgs_df["ErPrivatskole"] == False)
    ]
    nedlagte_offentlige_skoler_vgs_df.to_csv(
        f"nedlagte_offentlige_vgs_{dato}.csv", index=False
    )

    # Grunnskoler
    nedlagte_grunnskoler_df = nedlagte_skoler_df[
        (nedlagte_skoler_df["ErGrunnskole"] == True)
    ]
    nedlagte_private_grunnskoler_df = nedlagte_grunnskoler_df[
        (nedlagte_grunnskoler_df["ErPrivatskole"] == True)
    ]
    nedlagte_private_grunnskoler_df.to_csv(
        f"nedlagte_private_grunnskoler_{dato}.csv", index=False
    )
    nedlagte_offentlige_grunnskoler_df = nedlagte_grunnskoler_df[
        (nedlagte_grunnskoler_df["ErPrivatskole"] == False)
    ]
    nedlagte_offentlige_grunnskoler_df.to_csv(
        f"nedlagte_offentlige_grunnskoler_{dato}.csv", index=False
    )

if __name__ == "__main__":
    df = pd.read_csv("alle_skoler_test.csv")
    make_filtered_schools_csvs(df)