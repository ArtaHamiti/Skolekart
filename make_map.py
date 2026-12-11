import numpy as np
import folium as fm
import pandas as pd
from datetime import datetime


# Generell funksjon for å legge til data fra csv-fil til en FeatureGroup
def add_csv_to_feature_group(
    csv_file_name: str, feature_group: fm.FeatureGroup, icon_colour: str, icon_name: str
):
    df = pd.read_csv(csv_file_name, comment="#")
    for _, row in df.iterrows():
        popup_text = f"""
    <div style="width: 250px">
        <h4>{row["Navn"]}</h4>
        <hr>
        <b>Elevtall:</b> {round(row["Elevtall"]) if pd.notna(row["Elevtall"]) else "Ikke registrert"}<br>
        <b>Antall ansatte:</b> {round(row["AntallAnsatte"]) if pd.notna(row["AntallAnsatte"]) else "Ikke registrert"}<br>
        <b>Oppstart:</b> {pd.to_datetime(row["OppstartsEllerStiftelsesdato"]).strftime("%d.%m.%Y") if pd.notnull(row["OppstartsEllerStiftelsesdato"]) else "Ukjent"}<br>
        {f'<b>Nedlagt:</b> {pd.to_datetime(row["UtgaattDato"]).strftime("%d.%m.%Y") if pd.notnull(row["UtgaattDato"]) else "Ukjent"}<br>' if not row["ErAktiv"] else ""}
    </div>
"""
        fm.Marker(
            location=[row["Breddegrad"], row["Lengdegrad"]],
            popup=popup_text,
            icon=fm.Icon(
                color=icon_colour, icon=icon_name, prefix="fa"
            ),  # Velg herfra: https://fontawesome.com/icons?d=gallery
        ).add_to(feature_group)
        
def make_map(dato_for_filtrerte_filer: str = datetime.now().strftime("%d%m%Y_%H%M"), filename:str = "index.html"):
    Norway_coords = [59.9127, 10.7461]
    # Lage et kart over Norge
    m = fm.Map(location=Norway_coords, zoom_start=7, tiles="OpenStreetMap")

    # Lag ulike grupper
    # Private vgs
    private_vgs_godkjent_etter_lov = fm.FeatureGroup(name="Private videregående skoler godkjent etter lov")
    private_vgs_ikke_godkjent_etter_lov = fm.FeatureGroup(name="Private videregående skoler ikke godkjent etter lov", show=False)
    nedlagte_private_vgs = fm.FeatureGroup(
        name="Nedlagte private videregående skoler", show=False
    )
    # Offentlige vgs
    offentlige_vgs = fm.FeatureGroup(name="Offentlige videregående skoler", show=False)
    nedlagte_offentlige_vgs = fm.FeatureGroup(
        name="Nedlagte offentlige videregående skoler", show=False
    )
    # Private grunnskoler
    private_grunnskoler_godkjent_etter_lov = fm.FeatureGroup(name="Private grunnskoler godkjent etter lov", show=False)
    private_grunnskoler_ikke_godkjent_etter_lov = fm.FeatureGroup(name="Private grunnskoler ikke godkjent etter lov", show=False)
    nedlagte_private_grunnskoler = fm.FeatureGroup(
        name="Nedlagte private grunnskoler", show=False
    )
    # Offentlige grunnskoler
    offentlige_grunnskoler = fm.FeatureGroup(name="Offentlige grunnskoler", show=False)
    nedlagte_offentlige_grunnskoler = fm.FeatureGroup(
        name="Nedlagte offentlige grunnskoler", show=False
    )

    # Legg csv-filene til som feature group
    # Private vgs
    add_csv_to_feature_group(
        f"aktive_private_vgs_godkjent_etter_lov_{dato_for_filtrerte_filer}.csv",
        private_vgs_godkjent_etter_lov,
        "darkblue",
        "graduation-cap"
    )

    add_csv_to_feature_group(
            f"aktive_private_vgs_ikke_godkjent_etter_lov_{dato_for_filtrerte_filer}.csv",
            private_vgs_ikke_godkjent_etter_lov,
            "darkblue",
            "graduation-cap"
        )

    add_csv_to_feature_group(
            f"nedlagte_private_vgs_{dato_for_filtrerte_filer}.csv",
            nedlagte_private_vgs,
            "lightblue",
            "graduation-cap",
        )

    # Offentlige vgs
    add_csv_to_feature_group(
        f"aktive_offentlige_vgs_{dato_for_filtrerte_filer}.csv",
        offentlige_vgs,
        "darkgreen",
        "graduation-cap"
    )

    add_csv_to_feature_group(
        f"nedlagte_offentlige_vgs_{dato_for_filtrerte_filer}.csv",
        nedlagte_offentlige_vgs,
        "lightgreen",
        "graduation-cap",
    )

    # Private grunnskoler
    add_csv_to_feature_group(
        f"aktive_private_grunnskoler_godkjent_etter_lov_{dato_for_filtrerte_filer}.csv",
        private_grunnskoler_godkjent_etter_lov,
        "darkblue",
        "school"
    )

    add_csv_to_feature_group(
        f"aktive_private_grunnskoler_ikke_godkjent_etter_lov_{dato_for_filtrerte_filer}.csv",
        private_grunnskoler_ikke_godkjent_etter_lov,
        "darkblue",
        "school"
    )

    add_csv_to_feature_group(
        f"nedlagte_private_grunnskoler_{dato_for_filtrerte_filer}.csv",
        nedlagte_private_grunnskoler,
        "lightblue",
        "school",
    )

    # Offentlige grunnskoler
    add_csv_to_feature_group(
        f"aktive_offentlige_grunnskoler_{dato_for_filtrerte_filer}.csv",
        offentlige_grunnskoler,
        "darkgreen",
        "school",
    )

    add_csv_to_feature_group(
        f"nedlagte_offentlige_grunnskoler_{dato_for_filtrerte_filer}.csv",
        nedlagte_offentlige_grunnskoler,
        "lightgreen",
        "school",
    )

    # Legg gruppen til kartet
    private_vgs_godkjent_etter_lov.add_to(m)
    private_vgs_ikke_godkjent_etter_lov.add_to(m)
    offentlige_vgs.add_to(m)
    nedlagte_private_vgs.add_to(m)
    nedlagte_offentlige_vgs.add_to(m)
    private_grunnskoler_godkjent_etter_lov.add_to(m)
    private_grunnskoler_ikke_godkjent_etter_lov.add_to(m)
    offentlige_grunnskoler.add_to(m)
    nedlagte_private_grunnskoler.add_to(m)
    nedlagte_offentlige_grunnskoler.add_to(m)

    # Legg til lagkontroll
    fm.LayerControl(collapsed=False).add_to(m)

    m.save(filename)


if __name__ == "__main__":
    pass