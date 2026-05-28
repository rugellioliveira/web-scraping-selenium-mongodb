import pandas as pd


def limpar_dados(df):

    df["preco"] = (
        df["preco"]
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )

    df["preco"] = pd.to_numeric(
        df["preco"],
        errors="coerce"
    )

    df = df.drop_duplicates()

    return df