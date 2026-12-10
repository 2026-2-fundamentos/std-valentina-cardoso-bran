from src.datos import leer_datos


def pregunta_12():
    sumas = {}
    for r in leer_datos():
        total = sum(numero for _, numero in r["metrics"])
        sumas[r["letter"]] = sumas.get(r["letter"], 0) + total
    return dict(sorted(sumas.items()))