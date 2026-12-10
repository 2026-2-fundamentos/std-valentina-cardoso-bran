from src.datos import leer_datos


def pregunta_08():
    grupos = {}
    for r in leer_datos():
        grupos.setdefault(r["value"], set()).add(r["letter"])
    return [(k, sorted(v)) for k, v in sorted(grupos.items())]