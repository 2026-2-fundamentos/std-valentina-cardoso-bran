from src.datos import leer_datos


def pregunta_09():
    conteo = {}
    for r in leer_datos():
        for clave, _ in r["metrics"]:
            conteo[clave] = conteo.get(clave, 0) + 1
    return dict(sorted(conteo.items()))