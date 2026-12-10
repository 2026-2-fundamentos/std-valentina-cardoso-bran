import pandas as pd


def build_cohort_analysis() -> pd.DataFrame:
    """
    Una tienda quiere saber si sus clientes vuelven a comprar después de su
    primera compra. Para responder, agrupe a los clientes en cohortes según
    el mes de su primera compra y mida, mes a mes, qué proporción de cada
    cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
    orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

    Use estas definiciones:

    - `cohort_month`: el mes de la primera compra del cliente, escrito como
      `AAAA-MM`.
    - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
      mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
    - `active_customers`: la cantidad de clientes distintos de la cohorte que
      compraron en ese período.
    - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
      clientes activos en el período 0.
    - `retention_rate`: `active_customers` sobre `cohort_size`.

    Genere dos archivos en `submission/`:

    1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
       `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
       `retention_rate`, y una fila por cada combinación cohorte–período
       observada, ordenadas por cohorte y período.

    2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
       con una fila por cohorte (eje vertical) y una columna por período
       (eje horizontal). Muestre los valores como porcentajes. Los períodos
       que todavía no se pueden observar para una cohorte no significan
       retención cero: déjelos vacíos en el mapa.

    La función también debe retornar la tabla de retención.

    Ejemplo del formato de `cohort_retention.csv`:

        cohort_month,period_index,active_customers,cohort_size,retention_rate
        2022-01,0,100,100,1.0
        2022-01,1,26,100,0.26
        ...
    """
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def build_cohort_analysis() -> pd.DataFrame:
    """Calcula la retención por cohorte y dibuja el mapa de calor."""
    df = pd.read_csv(
        "data/sales.csv.gz", sep=None, engine="python", encoding="utf-8-sig"
    )

    df["order_month"] = pd.to_datetime(df["OrderDate"]).dt.to_period("M")
    df["cohort"] = df.groupby("CustomerID")["order_month"].transform("min")
    df["period_index"] = (
        (df["order_month"].dt.year - df["cohort"].dt.year) * 12
        + (df["order_month"].dt.month - df["cohort"].dt.month)
    )

    tabla = (
        df.groupby(["cohort", "period_index"])["CustomerID"]
        .nunique()
        .reset_index(name="active_customers")
    )
    tamanos = tabla[tabla["period_index"] == 0].set_index("cohort")["active_customers"]
    tabla["cohort_size"] = tabla["cohort"].map(tamanos).astype(int)
    tabla["retention_rate"] = tabla["active_customers"] / tabla["cohort_size"]

    
    matriz = tabla.pivot(
        index="cohort", columns="period_index", values="retention_rate"
    )
    matriz = matriz.reindex(columns=range(tabla["period_index"].max() + 1))

    
    ultimo = df["order_month"].max()
    for cohorte in matriz.index:
        maximo = (ultimo.year - cohorte.year) * 12 + ultimo.month - cohorte.month
        for periodo in matriz.columns:
            if periodo <= maximo and pd.isna(matriz.loc[cohorte, periodo]):
                matriz.loc[cohorte, periodo] = 0

    tabla = tabla.rename(columns={"cohort": "cohort_month"})
    tabla["cohort_month"] = tabla["cohort_month"].astype(str)
    tabla = tabla[[
        "cohort_month", "period_index", "active_customers",
        "cohort_size", "retention_rate",
    ]]

    os.makedirs("submission", exist_ok=True)
    tabla.to_csv("submission/cohort_retention.csv", index=False)

    filas, columnas = matriz.shape
    fig, ax = plt.subplots(figsize=(columnas * 0.7 + 3, filas * 0.5 + 2))
    imagen = ax.imshow(matriz.values, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(columnas), labels=matriz.columns)
    ax.set_yticks(range(filas), labels=matriz.index.astype(str))
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte")
    ax.set_title("Retención por cohorte")

    for i in range(filas):
        for j in range(columnas):
            valor = matriz.iat[i, j]
            if pd.notna(valor):
                color = "white" if valor > 0.5 else "black"
                ax.text(j, i, f"{valor:.0%}", ha="center", va="center",
                        color=color, fontsize=8)

    fig.colorbar(imagen, ax=ax, format=matplotlib.ticker.PercentFormatter(1))
    fig.tight_layout()
    fig.savefig("submission/cohort_retention_heatmap.png", dpi=150)
    plt.close(fig)

    return tabla