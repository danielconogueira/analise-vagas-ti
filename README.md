# 📊 Análise de Vagas de TI — LinkedIn Job Postings (2023-2024)

Projeto de análise de dados desenvolvido em Python, utilizando uma base pública com **mais de 123.000 vagas** do LinkedIn para extrair insights sobre o mercado de trabalho em Tecnologia da Informação.

---

## 🚀 O que o projeto faz

- 📥 Carrega e processa uma base de dados real com 123.849 vagas de emprego
- 🔍 Filtra automaticamente as **20.490 vagas de TI** usando palavras-chave relevantes
- 🧹 Realiza limpeza e tratamento dos dados com pandas
- 📊 Gera 3 gráficos analíticos salvos em PNG
- 💾 Exporta um CSV com as 100 principais vagas filtradas

---

## 📈 Gráficos Gerados

### 🔵 Top 10 Cargos Mais Anunciados
![Gráfico de Cargos](grafico_cargos.png)

### 🟦 Top 10 Empresas que Mais Contratam em TI
![Gráfico de Empresas](grafico_empresas.png)

### 🥧 Distribuição por Tipo de Trabalho
![Gráfico de Tipo de Trabalho](grafico_tipo_trabalho.png)

---

## 🧠 Principais Insights

- **Software Engineer** é o cargo mais anunciado, com 182 vagas
- **Data Analyst** aparece em 4º lugar, reforçando a alta demanda por profissionais de dados
- **76%** das vagas de TI são em regime Full-Time
- **Capital One** e **Dice** lideram como as empresas que mais contratam, com 245 vagas cada
- Vagas de **Contract** representam 21,6% — dado relevante para quem busca trabalho freelance

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)

- **Python 3.12**
- **pandas** — carregamento, filtragem e análise dos dados
- **matplotlib** — geração dos gráficos

---

## ⚙️ Como Executar

### Pré-requisitos

- Python 3.8+
- Base de dados: [LinkedIn Job Postings — Kaggle](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings) (arquivo `postings.csv`)

### Instalação

```bash
# Clone o repositório
git clone https://github.com/danielconogueira/analise-vagas-ti.git

# Acesse a pasta
cd analise-vagas-ti

# Instale as dependências
pip install pandas matplotlib
```

### Execução

```bash
python scraper.py
```

### Saída esperada

```
Carregando dados...
Total de vagas carregadas: 123849

Vagas de TI encontradas: 20490

Salvo: grafico_cargos.png
Salvo: grafico_empresas.png
Salvo: grafico_tipo_trabalho.png

Resumo salvo como: vagas_ti_filtradas.csv
Total de vagas de TI analisadas: 20490
```

---

## 📁 Estrutura do Projeto

```
analise-vagas-ti/
│
├── scraper.py                  # Script principal de análise
├── postings.csv                # Base de dados (baixar do Kaggle)
├── grafico_cargos.png          # Gráfico: Top 10 cargos
├── grafico_empresas.png        # Gráfico: Top 10 empresas
├── grafico_tipo_trabalho.png   # Gráfico: Distribuição por tipo
├── vagas_ti_filtradas.csv      # CSV com vagas filtradas
└── README.md
```

> ⚠️ O arquivo `postings.csv` não está incluso no repositório por ser muito grande (516 MB). Faça o download direto pelo link do Kaggle acima.

---

## 🎓 Contexto

Projeto desenvolvido como parte do portfólio pessoal para prática de **análise de dados com Python**, explorando conceitos de limpeza de dados, filtragem, agregação e visualização com matplotlib.

---

## 👨‍💻 Autor

**Daniel Corrêa Nogueira**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/danielconogueira/)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=flat&logo=github&logoColor=white)](https://github.com/danielconogueira)
