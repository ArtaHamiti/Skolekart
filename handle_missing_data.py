import pandas as pd

dato = "04122026_1306"
aktive_offentlige_grunnskoler = pd.read_csv("aktive_offentlige_grunnskoler_{dato}")

print(aktive_offentlige_grunnskoler)

