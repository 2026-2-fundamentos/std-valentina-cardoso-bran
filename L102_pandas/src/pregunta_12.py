import pandas as pd


def pregunta_12():
    tbl2 = pd.read_csv("data/tbl2.tsv", sep="\t")
    tbl2["c5"] = tbl2["c5a"] + ":" + tbl2["c5b"].astype(str)
    textos = tbl2.groupby("c0")["c5"].apply(lambda x: ",".join(sorted(x)))
    return textos.reset_index()
