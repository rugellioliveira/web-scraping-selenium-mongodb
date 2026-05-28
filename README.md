## Estrutura do projeto

```text
web-scraping-selenium-mongodb/
│
├── data/
│   └── produtos_amazon.csv
│
├── images/
│
├── notebooks/
│   └── exploracao.ipynb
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

## Como executar

### Criar ambiente virtual

```bash
python -m venv venv
```

---

### Ativar ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

### Instalar dependências

```bash
pip install -r requirements.txt
```

---

### Executar pipeline

```bash
python src/main.py
```