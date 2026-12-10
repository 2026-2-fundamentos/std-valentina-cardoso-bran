import re

import pandas as pd


def pregunta_01():
    """Convierte data/clusters_report.txt en un DataFrame de Pandas."""
    with open("data/clusters_report.txt", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    filas = []
    for linea in lineas:
        # ¿Es el inicio de un clúster? número, cantidad, porcentaje y texto
        inicio = re.match(r"^\s*(\d+)\s+(\d+)\s+(\d+[,.]\d+)\s*%(.*)$", linea)

        if inicio:
            numero, cantidad, porcentaje, texto = inicio.groups()
            filas.append({
                "cluster": int(numero),
                "cantidad_de_palabras_clave": int(cantidad),
                "porcentaje_de_palabras_clave": float(porcentaje.replace(",", ".")),
                "principales_palabras_clave": texto.strip(),
            })
        elif filas and linea.strip() and not linea.strip().startswith("---"):
            # Continuación de las palabras clave del último clúster
            filas[-1]["principales_palabras_clave"] += " " + linea.strip()

    for fila in filas:
        # Quita espacios dobles y el punto final
        texto = " ".join(fila["principales_palabras_clave"].split())
        texto = texto.rstrip(".")
        palabras = [p.strip() for p in texto.split(",") if p.strip()]
        fila["principales_palabras_clave"] = ", ".join(palabras)

    return pd.DataFrame(filas)