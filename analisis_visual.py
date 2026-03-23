import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# Conexión con la base de datos
c = sqlite3.connect("datos_mision.db")
df = pd.read_sql_query("SELECT * from estrellas",c)
c.close()

# Color y distancia
df["color"] = df["BPmag"] - df["RPmag"]
df["distancia"] = 1000 / df["Plx"]

# Hallando magnitud absoluta
df["M"] = df["Gmag"] - 5 * np.log10(df["distancia"] / 10)


df = df[(df["color"] > -1) & (df["color"] < 5)]

# Grafica
plt.figure(figsize=(6,8))

scatter = plt.scatter(
    df["color"],
    df["M"],
    c=df["color"],
    s=1,
    alpha=0.5,
    cmap="plasma"
)
plt.gca().invert_yaxis()

plt.xlabel("Color (BP - RP)")
plt.ylabel("Magnitud Absoluta (G)")
plt.title("Diagrama Hertzsprung-Russell")

plt.savefig("resultado.png", dpi=300)


