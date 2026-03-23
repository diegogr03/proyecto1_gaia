import pandas as pd
import sqlite3

df = pd.read_csv("gaia.csv")
df = df.dropna()

# conexión a base de datos
c = sqlite3.connect("datos_mision.db")
df.to_sql("estrellas", c, if_exists="replace", index=False)
c.close


print("Se creó db")
print(df.head())
