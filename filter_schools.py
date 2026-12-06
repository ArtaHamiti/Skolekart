import requests
import pandas as pd
from datetime import datetime

# Filtrer for ulike skoler
chosen_columns = [
    "Navn",
    "Organisasjonsnummer",
    "Breddegrad",
    "Lengdegrad",
    "Fylkesnummer",
    "ErAktiv",
    "UtgaattDato",
    "ErPrivatskole",
    "ErVideregaaendeSkole",
    "ErGrunnskole",
    "ErOffentligSkole",
    "ErSpesialskole",
    "Godkjenningslov",
    "Elevtall",
    "AntallAnsatte",
    "OppstartsEllerStiftelsesdato",
]
alle_skoler_df = pd.read_csv(
    "all_schools_041226_1055.csv", sep=",", header=None, names=chosen_columns
)

dato = datetime.now().strftime("%d%m%Y_%H%M")
# Aktive skoler
aktive_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == True]
# Videregående skoler
aktive_vgs_df = aktive_skoler_df[(aktive_skoler_df["ErVideregaaendeSkole"] == True)]
aktive_private_vgs_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == True)]
aktive_private_vgs_df.to_csv(f"aktive_private_vgs_{dato}.csv", index=False)
aktive_offentlige_skoler_vgs_df = aktive_vgs_df[
    (aktive_vgs_df["ErPrivatskole"] == False)
]
aktive_offentlige_skoler_vgs_df.to_csv(f"aktive_offentlige_vgs_{dato}.csv", index=False)

# Grunnskoler
aktive_grunnskoler_df = aktive_skoler_df[(aktive_skoler_df["ErGrunnskole"] == True)]
aktive_private_grunnskoler_df = aktive_grunnskoler_df[
    (aktive_grunnskoler_df["ErPrivatskole"] == True)
]
aktive_private_grunnskoler_df.to_csv(
    f"aktive_private_grunnskoler_{dato}.csv", index=False
)
aktive_offentlige_grunnskoler_df = aktive_grunnskoler_df[
    (aktive_grunnskoler_df["ErPrivatskole"] == False)
]
aktive_offentlige_grunnskoler_df.to_csv(
    f"aktive_offentlige_grunnskoler_{dato}.csv", index=False
)

# Nedlagte skoler
nedlagte_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == False]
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
