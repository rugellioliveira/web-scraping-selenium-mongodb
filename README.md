# Web Scraping Amazon + MongoDB

![alt text](<imagens/web scraping.png>)

Pipeline ETL desenvolvido em Python para coleta automatizada de produtos da Amazon utilizando Selenium.

O projeto realiza:

- Extração de dados de produtos
- Tratamento e padronização das informações
- Armazenamento em MongoDB

---

# Tecnologias utilizadas

- Python
- Selenium
- Pandas
- MongoDB
- PyMongo
- Jupyter Notebook

---

# Fluxo ETL

## Extração (Extract)

O scraper acessa automaticamente a Amazon utilizando Selenium, realiza buscas por produtos e coleta informações como:

- Nome do produto
- Preço
- Avaliação
- Página da pesquisa

---

## Transformação (Transform)

Os dados coletados passam por tratamento:

- Padronização de preços
- Estruturação em DataFrame

---

## Carga (Load)

Após o tratamento, os dados são enviados para o MongoDB para armazenamento e futuras análises.

---

# Estrutura do projeto

```text
web-scraping-selenium-mongodb/
│
├── data/
│   └── produtos_amazon.csv
│
├── images/
│   ├── mongodb.png
│   ├── navegador_chrome.png
│   ├── terminal.png
│   └── web scraping.png
│
├── notebooks/
│   ├── exploracao_mongodb.ipynb
│   └── exploracao_scraper.ipynb
│
├── src/
│   ├── scraper.py
│   ├── transform.py
│   ├── mongodb.py
│   └── main.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

# Como executar

## 1. Clonar repositório

```bash
git clone https://github.com/rugellioliveira/web-scraping-selenium-mongodb.git
```

```bash
cd web-scraping-selenium-mongodb
```

---

## 2. Criar ambiente virtual

```bash
python -m venv venv
```

---

## 3. Ativar ambiente virtual

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 5. Configurar variáveis de ambiente

Crie um arquivo `.env` baseado no `.env.example`.

Exemplo:

```env
MONGO_URI=sua_string_de_conexao
```

---

## 6. Executar pipeline

```bash
python src/main.py
```

---

# Resultados:
<table>
  <tr>
    <td align="center">
      <img src="imagens/navegador_chrome.png" width="400"/><br>
      <sub>Coleta de dados na Amazon</sub>
    </td>
    <td align="center">
      <img src="imagens/terminal.png" width="400"/><br>
      <sub>Terminal</sub>
    </td>
    <td align="center">
      <img src="imagens/mongodb.png" width="400"/><br>
      <sub>Dados armazenados no MongoDB</sub>
    </td>
  </tr>
</table>

---

# Possíveis melhorias

- Dockerização do projeto
- Pipeline agendado com Airflow
- Dashboard com Streamlit
- Logs e monitoramento
- Testes automatizados

---

Documentação gerada em 2026-05-27