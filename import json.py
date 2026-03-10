import json

estudiantes = [
    {"documento": 11, "nombre": "maria", "edad": 23, "promedio": 4.2},
    {"documento": 12, "nombre": "pedro", "edad": 21, "promedio": 3.9},
    {"documento": 13, "nombre": "sara", "edad": 18, "promedio": 4.4}
]

with open("estudiantes.json", "w", encoding="utf-8") as archivo:
    json.dump(estudiantes, archivo, indent=4)

import pandas as pd

datos = pd.read_json("estudiantes.json")

print(datos)