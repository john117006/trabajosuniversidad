import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
carpeta_actual = Path(__file__).parent
ruta_csv = carpeta_actual / "equiposChampions.csv"
equipos = np.genfromtxt(ruta_csv, delimiter=",", dtype=str, skip_header=1, usecols=0, encoding="utf-8")
datos_num = np.genfromtxt(ruta_csv, delimiter=",", dtype=int, skip_header=1, usecols=(2,3,4,5,6), encoding="utf-8")

ganados = datos_num[:, 0]
empates = datos_num[:, 1]
perdidos = datos_num[:, 2]
goles_favor = datos_num[:, 3]
goles_contra = datos_num[:, 4]

puntos = ganados * 3 + empates
diferencia_goles = goles_favor - goles_contra

tabla = pd.DataFrame({
    "Equipo": equipos,
    "puntos": puntos,
    "diferencia_goles": diferencia_goles,})
tabla.to_csv("tablaChampions.csv", index=False, encoding="utf-8")
tabla_ordenada = tabla.sort_values(by=["puntos", "diferencia_goles"], ascending=[False, False])

plt.figure(figsize=(11, 7))
barrs = plt.bar(tabla_ordenada["Equipo"], tabla_ordenada["puntos"], color="blue")
plt.title("Tabla de Posiciones Champions League")
plt.xlabel("Equipos", fontsize=12)
plt.ylabel("Puntos", fontsize=12)
plt.ylim(0, max(tabla_ordenada["puntos"]) + 10)
plt.grid(axis="y", linestyle="--", alpha=0.7)

for bar in barrs:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height, str(height), ha="center", va="bottom", fontsize=10)
plt.tight_layout()
plt.savefig("tablaChampions.png")
plt.show()