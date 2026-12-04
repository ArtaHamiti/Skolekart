import numpy as np
import folium as fm
import pandas as pd

Norway_coords = [59.9127, 10.7461]
# Lage et kart over Norge
m = fm.Map(location=Norway_coords, zoom_start=7, tiles="OpenStreetMap")

# Lag ulike grupper
private_vgs = fm.FeatureGroup(name="Private videregående skoler")
offentlige_vgs = fm.FeatureGroup(name="Offentlige videregående skoler", show=False)
nedlagte_private_vgs = fm.FeatureGroup(name="Nedlagte private videregående skoler", show=False)
nedlagte_offentlige_vgs = fm.FeatureGroup(name="Nedlagte offentlige videregående skoler")

private_grunnskoler = fm.FeatureGroup(name="Private grunnskoler", show=False)
offentlige_grunnskoler = fm.FeatureGroup(name="Offentlige grunnskoler", show=False)
nedlagte_private_grunnskoler = fm.FeatureGroup(name="Nedlagte private grunnskoler", show=False)
nedlagte_offentlige_grunnskoler = fm.FeatureGroup(name="Nedlagte offentlige grunnskoler", show=False)

# Generell funksjon for å legge til data fra csv-fil til en FeatureGroup
def add_csv_to_feature_group(csv_file_name: str, feature_group: fm.FeatureGroup, icon_colour: str, icon_name: str):
    df = pd.read_csv(csv_file_name, comment="#")
    for _, row in df.iterrows():
        # Teksten som vises når man klikker på markøren
        popup_text = f"""
    <div style="width: 250px">
        <h4>{row['Navn']}</h4>
        <hr>
        <b>Elevtall:</b> {round(row["Elevtall"]) if pd.notna(row["Elevtall"]) else "Ikke registrert"}<br>
        <b>Antall ansatte:</b> {round(row["AntallAnsatte"]) if pd.notna(row["AntallAnsatte"]) else "Ikke registrert"}<br>
        <b>Oppstart:</b> {pd.to_datetime(row['OppstartsEllerStiftelsesdato']).strftime('%d.%m.%Y') if pd.notnull(row['OppstartsEllerStiftelsesdato']) else 'Ukjent'}<br>
        <b>Nedlagt:</b> {pd.to_datetime(row['UtgaattDato']).strftime('%d.%m.%Y') if pd.notnull(row['UtgaattDato']) else 'Nei'}<br>
    </div>
"""
        fm.Marker(
            location=[row["Breddegrad"], row["Lengdegrad"]],
            popup=popup_text,
            icon=fm.Icon(color=icon_colour, icon = icon_name, prefix="fa") # Velg herfra: https://fontawesome.com/icons?d=gallery
        ).add_to(feature_group)

#add_csv_to_feature_group("privatskoler_vgs_med_manuell_fiks.csv", private_vgs, "blue", "graduation-cap")
#add_csv_to_feature_group("privatskoler_vgs_godkjente_etter_privatskoleloven_per_2025.csv", private_vgs, "darkblue", "graduation-cap")
#add_csv_to_feature_group("offentlige_vgs_med_manuell_fiks.csv", offentlige_vgs, "darkgreen", "graduation-cap")
#add_csv_to_feature_group("private_grunnskoler_godkjente_etter_privatskoleloven_per_2025.csv", private_grunnskoler, "blue", "school")
#add_csv_to_feature_group("offentlige_grunnskoler_med_manuell_fiks.csv", offentlige_grunnskoler, "green", "school")

dato = "04122026_1306"
add_csv_to_feature_group(f"aktive_private_vgs_{dato}.csv", private_vgs, "blue", "graduation-cap")
add_csv_to_feature_group(f"aktive_offentlige_vgs_{dato}.csv", offentlige_vgs, "darkgreen", "graduation-cap")
add_csv_to_feature_group(f"nedlagte_private_vgs_{dato}.csv", nedlagte_private_vgs, "lightblue", "graduation-cap")
add_csv_to_feature_group(f"nedlagte_offentlige_vgs_{dato}.csv", nedlagte_offentlige_vgs, "lightgreen", "graduation-cap")
add_csv_to_feature_group(f"aktive_private_grunnskoler_{dato}.csv", private_grunnskoler, "blue", "school")
add_csv_to_feature_group(f"aktive_offentlige_grunnskoler_{dato}.csv", offentlige_grunnskoler, "green", "school")
add_csv_to_feature_group(f"nedlagte_private_grunnskoler_{dato}.csv", nedlagte_private_grunnskoler, "lightblue", "school")
add_csv_to_feature_group(f"nedlagte_offentlige_grunnskoler_{dato}.csv", nedlagte_offentlige_grunnskoler, "lightgreen", "school")

# Legg gruppen til kartet
private_vgs.add_to(m)
offentlige_vgs.add_to(m)
nedlagte_private_vgs.add_to(m)
nedlagte_offentlige_vgs.add_to(m)
private_grunnskoler.add_to(m)
offentlige_grunnskoler.add_to(m)
nedlagte_private_grunnskoler.add_to(m)
nedlagte_offentlige_grunnskoler.add_to(m)

# Legg til lagkontroll
fm.LayerControl(collapsed=False).add_to(m)

m.save(f"test_{dato}.html")
