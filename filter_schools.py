import requests
import pandas as pd

# Filtrer for ulike skoler
chosen_columns = ["Navn", "Organisasjonsnummer", "Breddegrad", "Lengdegrad", "Fylkesnummer", "ErAktiv", "UtgaattDato", "ErPrivatskole", "ErVideregaaendeSkole", "ErGrunnskole", "ErOffentligSkole", "ErSpesialskole", "Godkjenningslov", "Elevtall", "AntallAnsatte", "OppstartsEllerStiftelsesdato"]
alle_skoler_df = pd.read_csv("all_schools_041226_1055.csv", sep=",", header=None, names=chosen_columns)

# Aktive skoler
aktive_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == True]
# Videregående skoler
aktive_vgs_df = aktive_skoler_df[(aktive_skoler_df["ErVideregaaendeSkole"] == True)]
aktive_private_vgs_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == True)]
aktive_offentlige_skoler_vgs_df = aktive_vgs_df[(aktive_vgs_df["ErPrivatskole"] == False)]
# Grunnskoler
aktive_grunnskoler_df = aktive_skoler_df[(aktive_skoler_df["ErGrunnskole"] == True)]
aktive_private_grunnskoler_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == True)]
aktive_offentlige_grunnskoler_df = aktive_grunnskoler_df[(aktive_grunnskoler_df["ErPrivatskole"] == False)]

# Nedlagte skoler
nedlagte_skoler_df = alle_skoler_df[alle_skoler_df["ErAktiv"] == False]
# Videregående skoler
nedlagte_vgs_df = nedlagte_skoler_df[(nedlagte_skoler_df["ErVideregaaendeSkole"] == True)]
nedlagte_privatskoler_vgs_df = nedlagte_vgs_df[(nedlagte_vgs_df["ErPrivatskole"] == True)]
nedlagte_offentlige_skoler_vgs_df = nedlagte_vgs_df[(nedlagte_vgs_df["ErPrivatskole"] == False)]
# Grunnskoler
nedlagte_grunnskoler_df = nedlagte_skoler_df[(nedlagte_skoler_df["ErGrunnskole"] == True)]
nedlagte_private_grunnskoler_df = nedlagte_grunnskoler_df[(nedlagte_grunnskoler_df["ErPrivatskole"] == True)]
nedlagte_offentlige_grunnskoler_df = nedlagte_grunnskoler_df[(nedlagte_grunnskoler_df["ErPrivatskole"] == False)]



print(aktive_private_vgs_df[:10])

#get_coordinates(base_url_info_per_school, privatskoler_vgs, "privatskoler_vgs.csv")         
#get_coordinates(base_url_info_per_school, private_grunnskoler, "private_grunnskoler.csv")     
#get_coordinates(base_url_info_per_school, offentlige_skoler_vgs, "offentlige_vgs.csv")
#get_coordinates(base_url_info_per_school, offentlige_grunnskoler, "offentlige_grunnskoler.csv")