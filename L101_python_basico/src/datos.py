import gzip


def leer_datos():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        lineas = archivo.read().splitlines()

    separador = ","
    for candidato in ["\t", ";", "|"]:
        if candidato in lineas[0]:
            separador = candidato
            break

    datos = []
    for linea in lineas:
        columnas = [c.strip().strip('"') for c in linea.split(separador)]
        # Se salta los títulos y las líneas vacías
        if len(columnas) < 5 or not columnas[1].isdigit():
            continue

        letra, valor, fecha, codigos, metricas = columnas
        pares = [par.split(":") for par in metricas.split(",")]

        datos.append({
            "letter": letra,
            "value": int(valor),
            "date": fecha,
            "codes": codigos.split(","),
            "metrics": [(clave, int(num)) for clave, num in pares],
        })

    return datos