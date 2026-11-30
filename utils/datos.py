import csv
import json
from pathlib import Path

CARPETA_DATOS = Path(__file__).resolve().parent.parent / "data"


def leer_csv(nombre_archivo):
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def leer_json(nombre_archivo):
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)
