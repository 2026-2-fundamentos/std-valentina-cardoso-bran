from src.datos import leer_datos


def pregunta_02():
    conteo = {}
    for r in leer_datos():
        conteo[r["letter"]] = conteo.get(r["letter"], 0) + 1
    return sorted(conteo.items())