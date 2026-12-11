import pandas as pd
from datetime import datetime

dato = datetime.now().strftime("%d%m%Y_%H%M")
orgnr = "Organisasjonsnummer"

alle_skoler_df = pd.read_csv("alle_skoler_11122026_0829.csv", dtype={orgnr: str}, comment="#")
#print(alle_skoler_df)

alle_skoler_uten_koords_df = alle_skoler_df[(alle_skoler_df["Breddegrad"] == 0) & (alle_skoler_df["Lengdegrad"] == 0)]
print(alle_skoler_uten_koords_df[orgnr].dtype)
#print(len(alle_skoler_uten_koords_df))

#alle_skoler_uten_koords_df.to_csv("alle_skoler_som_mangler_koordinater.csv", index=False)

skoler_uten_koord_df = pd.read_csv("skoler_som_mangler_koordinater.csv", dtype={orgnr: str}, comment="#")
print(skoler_uten_koord_df[orgnr].dtype)

def fill_coords(df_source, df_target):
    for _, row in df_source.iterrows():
        mask = df_target["Organisasjonsnummer"] == row["Organisasjonsnummer"]

        missing = (
            df_target["Breddegrad"].isna() |
            df_target["Lengdegrad"].isna() |
            df_target["Breddegrad"].eq(0) |
            df_target["Lengdegrad"].eq(0)
        )

        update_mask = mask & missing

        df_target.loc[update_mask, "Breddegrad"] = row["Breddegrad"]
        df_target.loc[update_mask, "Lengdegrad"] = row["Lengdegrad"]
    return df_target

print(fill_coords(skoler_uten_koord_df, alle_skoler_uten_koords_df))

