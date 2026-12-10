import gzip


def pregunta_01():
    """
    Calcule la suma de los valores de la segunda columna (`value`) del
    archivo `data/data.csv.gz` y retorne el resultado como un número entero.

    Ejemplo del formato de la respuesta:

        214
    """
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        lineas = archivo.read().splitlines()

    # Detecta el separador de columnas
    separador = ","
    for candidato in ["\t", ";", "|"]:
        if candidato in lineas[0]:
            separador = candidato
            break

    total = 0
    for linea in lineas:
        columnas = linea.split(separador)
        # Se salta los títulos y las líneas vacías
        if len(columnas) > 1 and columnas[1].strip().isdigit():
            total += int(columnas[1])

    return total