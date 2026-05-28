from pymongo import MongoClient

from dotenv import load_dotenv

import os


load_dotenv()


def conectar_mongodb():

    uri = os.getenv("MONGO_URI")

    client = MongoClient(uri)

    db = client["amazon_db"]

    return db


def salvar_mongodb(df):

    db = conectar_mongodb()

    colecao = db["produtos"]

    # limpa dados antigos
    colecao.delete_many({})

    dados = df.to_dict("records")

    if len(dados) > 0:

        colecao.insert_many(dados)

    print("Dados salvos no MongoDB!")