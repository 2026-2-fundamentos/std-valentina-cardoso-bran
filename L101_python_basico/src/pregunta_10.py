from src.datos import leer_datos


def pregunta_10():
    return [(r["letter"], len(r["codes"]), len(r["metrics"])) for r in leer_datos()]