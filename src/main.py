import os

from scraper import coletar_produtos
from transform import limpar_dados
from mongodb import salvar_mongodb


def main():

    os.makedirs("data", exist_ok=True)

    print("Iniciando scraping...")

    df = coletar_produtos()

    print("Transformando dados...")

    df = limpar_dados(df)

    print("Salvando CSV...")

    df.to_csv(
        "data/produtos_amazon.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Enviando para MongoDB...")

    salvar_mongodb(df)

    print("Pipeline finalizado com sucesso!")


if __name__ == "__main__":

    main()