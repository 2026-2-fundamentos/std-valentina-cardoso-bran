from src.datos import leer_datos


def pregunta_11():
    sumas = {}
    for r in leer_datos():
        for codigo in r["codes"]:
            sumas[codigo] = sumas.get(codigo, 0) + r["value"]
    return dict(sorted(sumas.items()))