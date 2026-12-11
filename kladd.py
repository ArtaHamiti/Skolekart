import pandas as pd
from datetime import datetime

dato = datetime.now().strftime("%d%m%Y_%H%M")
print(dato)

alle_skoler_df = pd.read_csv("alle_skoler_test.csv", na_values=["nan", "NaN", ""])

test_df = alle_skoler_df[
    alle_skoler_df["Godkjenningslov"].isna()
]

print("Missing approval law:", len(test_df))

test_df = test_df[test_df["ErPrivatskole"] == True]
print("Also private:", len(test_df))