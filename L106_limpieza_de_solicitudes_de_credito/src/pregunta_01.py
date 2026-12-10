def pregunta_01():
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

import os

import pandas as pd


def pregunta_01():
    """Limpia las solicitudes de crédito y guarda el resultado."""

    df = pd.read_csv("data/solicitudes_de_credito.csv.gz", sep=";", index_col=0)

    columnas = [
        "sexo", "tipo_de_emprendimiento", "idea_negocio", "barrio", "estrato",
        "comuna_ciudadano", "fecha_de_beneficio", "monto_del_credito",
        "línea_credito",
    ]
    df = df[columnas]

    obligatorias = [c for c in columnas if c != "comuna_ciudadano"]
    df = df.dropna(subset=obligatorias).copy()

    textos = [
        "sexo", "tipo_de_emprendimiento", "idea_negocio", "barrio",
        "línea_credito",
    ]
    for col in textos:
        df[col] = (
            df[col]
            .str.lower()
            .str.replace(r"[_\-\s]+", " ", regex=True)
            .str.strip()
        )

    df["estrato"] = df["estrato"].astype(int)
    df["monto_del_credito"] = (
        df["monto_del_credito"]
        .astype(str)
        .str.replace(r"[$,\s]", "", regex=True)
        .astype(float)
        .astype(int)
    )

    fechas = df["fecha_de_beneficio"].str.strip().str.replace("-", "/")
    anio_primero = pd.to_datetime(fechas, format="%Y/%m/%d", errors="coerce")
    dia_primero = pd.to_datetime(fechas, format="%d/%m/%Y", errors="coerce")
    df["fecha_de_beneficio"] = anio_primero.fillna(dia_primero).dt.strftime("%Y-%m-%d")

    df = df.drop_duplicates()

    os.makedirs("submission", exist_ok=True)
    df.to_csv("submission/solicitudes_de_credito.csv", sep=";", index=False)