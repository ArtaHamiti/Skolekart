import pandas as pd

df1 = pd.read_csv("privatskoler_vgs.csv")
df2 = pd.read_csv("privatskoler_vgs_godkjente_etter_privatskoleloven_per_2025.csv")

diff = df1[~df1['Organisasjonsnummer'].isin(df2['Organisasjonsnummer'])]


print(diff)