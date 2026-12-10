from src.datos import leer_datos


def pregunta_07():
    grupos = {}
    for r in leer_datos():
        grupos.setdefault(r["value"], []).append(r["letter"])
    return sorted(grupos.items())