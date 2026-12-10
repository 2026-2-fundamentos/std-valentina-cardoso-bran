from src.datos import leer_datos


def pregunta_05():
    valores = {}
    for r in leer_datos():
        valores.setdefault(r["letter"], []).append(r["value"])
    return [(k, max(v), min(v)) for k, v in sorted(valores.items())]