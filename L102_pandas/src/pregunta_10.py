import pandas as pd


def pregunta_10():
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    textos = tbl0.groupby("c1")["c2"].apply(
        lambda x: ":".join(str(v) for v in sorted(x))
    )
    return textos.to_frame()