from src.datos import leer_datos


def pregunta_06():
    valores = {}
    for r in leer_datos():
        for clave, numero in r["metrics"]:
            valores.setdefault(clave, []).append(numero)
    return [(k, min(v), max(v)) for k, v in sorted(valores.items())]