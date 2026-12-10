from src.datos import leer_datos


def pregunta_04():
    conteo = {}
    for r in leer_datos():
        mes = r["date"].split("-")[1]
        conteo[mes] = conteo.get(mes, 0) + 1
    return sorted(conteo.items())