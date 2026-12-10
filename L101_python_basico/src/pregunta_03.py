from src.datos import leer_datos


def pregunta_03():
    sumas = {}
    for r in leer_datos():
        sumas[r["letter"]] = sumas.get(r["letter"], 0) + r["value"]
    return sorted(sumas.items())
