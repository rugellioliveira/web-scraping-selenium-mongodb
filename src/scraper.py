from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd

import time


def coletar_produtos(produto_pesquisado="notebook"):

    driver = webdriver.Chrome()

    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    driver.get("https://www.amazon.com.br/")

    campo = wait.until(
        EC.presence_of_element_located(
            (By.ID, "twotabsearchtextbox")
        )
    )

    campo.send_keys(produto_pesquisado)

    campo.send_keys(Keys.ENTER)

    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div.s-main-slot")
        )
    )

    print("Resultados carregados!")

    dados = []

    url_primeira_pagina = driver.current_url

    for pagina in range(1, 6):

        print(f"Coletando página {pagina}")

        if pagina > 1:

            driver.get(url_primeira_pagina)

            wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div.s-main-slot")
                )
            )

            for _ in range(pagina - 1):

                try:

                    proxima = wait.until(
                        EC.element_to_be_clickable(
                            (
                                By.CSS_SELECTOR,
                                "a.s-pagination-item.s-pagination-next"
                            )
                        )
                    )

                    proxima.click()

                    time.sleep(2)

                except:

                    print("Não foi possível navegar")

                    break

        produtos = driver.find_elements(
            By.CSS_SELECTOR,
            "div.s-result-item[data-component-type='s-search-result']"
        )

        for produto in produtos:

            try:

                nome = produto.find_element(
                    By.CSS_SELECTOR,
                    "h2 span"
                ).text

            except:

                nome = None

            try:

                preco = produto.find_element(
                    By.CSS_SELECTOR,
                    "span.a-price-whole"
                ).text

            except:

                preco = None

            try:

                avaliacao = produto.find_element(
                    By.CSS_SELECTOR,
                    "span.a-icon-alt"
                ).get_attribute("innerHTML")

            except:

                avaliacao = None

            if nome:

                dados.append({
                    "produto": nome,
                    "preco": preco,
                    "avaliacao": avaliacao,
                    "categoria_pesquisada": produto_pesquisado,
                    "pagina": pagina
                })

    driver.quit()

    df = pd.DataFrame(dados)

    return df