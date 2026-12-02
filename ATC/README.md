# Análise de Rotas Aéreas
### Consulta meteorológica e comparação de rotas

**Autor:** Rafael Costa Gadelha  
**Matricula:** 262027860
**Universidade:** Universidade de Brasília (UnB)  
**Disciplina:** Computação para Engenharia (CPE)  
**Professora:** Cláudia J. B. Abbas  
**Semestre:** 2º Semestre de 2026  
**Data de início:** 20/10/2026  

**Repositório:** [GitHub - CPE--Projeto-Final](https://github.com/RGadelhaa/CPE--Projeto-Final)

---

## 1. Sobre o projeto

O projeto **Análise de Rotas Aéreas** tem como objetivo consultar condições meteorológicas em diferentes pontos intermediários de rotas aéreas e comparar essas condições para identificar as opções mais favoráveis para uma viagem.

A aplicação utiliza dados meteorológicos disponibilizados pela API Open-Meteo. A partir das informações obtidas, o sistema calcula uma pontuação para cada rota e determina sua classificação meteorológica.

Além disso, os resultados das consultas são enviados automaticamente para uma planilha do Google Sheets, permitindo armazenar e acompanhar as análises realizadas.

O sistema foi desenvolvido em Python, utilizando Flask para a aplicação web.

## 2. Funcionalidades

- Seleção de um dos 10 destinos cadastrados a partir de Brasília (BSB).
- Comparação de 3 rotas diferentes para cada destino.
- Seleção da data e do horário da consulta meteorológica.
- Consulta de dados meteorológicos por meio da API Open-Meteo.
- Análise de seis variáveis meteorológicas.
- Cálculo de pontuação para cada rota.
- Classificação das condições meteorológicas em Favorável, Moderada ou Desfavorável.
- Identificação da rota ou das rotas com menor pontuação.
- Envio automático dos resultados para o Google Sheets.

## 3. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do projeto |
| Flask | Desenvolvimento da aplicação web |
| HTML | Estrutura da interface |
| CSS | Estilização da interface |
| Requests | Comunicação com APIs e envio de dados |
| Open-Meteo API | Consulta de dados meteorológicos |
| Google Sheets | Armazenamento dos resultados |
| Google Apps Script | Integração entre Python e Google Sheets |

## 4. Estrutura do projeto

O projeto está organizado da seguinte maneira:

```text
CPE--Projeto-Final/
│
├── main.py
├── rotas.py
├── meteorologia.py
├── analise.py
├── planilha.py
│
├── templates/
│   └── index.html
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Descrição dos arquivos

**`main.py`**

Arquivo principal da aplicação. Utiliza Flask para criar as rotas da aplicação web, receber as informações preenchidas pelo usuário, consultar os dados meteorológicos, executar as análises e enviar os resultados para a planilha.

**`rotas.py`**

Armazena os dados da origem, dos destinos e das rotas disponíveis. Utiliza dicionários para organizar as informações dos aeroportos e dos pontos intermediários.

**`meteorologia.py`**

Responsável por consultar a API Open-Meteo. Recebe as coordenadas geográficas, a data e o horário selecionados e retorna os dados meteorológicos correspondentes.

**`analise.py`**

Responsável por analisar as condições meteorológicas de cada rota. Calcula uma pontuação com base nas variáveis consultadas e determina sua classificação.

**`planilha.py`**

Responsável por organizar os resultados da análise e enviá-los para o Google Sheets por meio de uma requisição HTTP POST.

**`templates/index.html`**

Contém a interface da aplicação, incluindo o formulário de seleção de destino, data e horário, além da apresentação dos resultados.

## 5. Destinos e rotas cadastradas

A origem utilizada pelo sistema é Brasília (BSB).

Atualmente, o projeto possui 10 destinos cadastrados, com 3 rotas diferentes para cada destino, totalizando 30 rotas.

| Código | Destino |
|---|---|
| GRU | Guarulhos |
| GIG | Rio de Janeiro |
| CNF | Belo Horizonte |
| SSA | Salvador |
| REC | Recife |
| FOR | Fortaleza |
| POA | Porto Alegre |
| CWB | Curitiba |
| BEL | Belém |
| MAO | Manaus |

Cada rota possui um ponto intermediário com coordenadas geográficas próprias. É nesse ponto que o sistema consulta as condições meteorológicas.

## 6. Funcionamento da análise meteorológica

A aplicação consulta seis variáveis meteorológicas por meio da API Open-Meteo:

- Precipitação (`precipitation`);
- Velocidade do vento (`wind_speed_10m`);
- Rajadas de vento (`wind_gusts_10m`);
- Cobertura de nuvens (`cloud_cover`);
- Temperatura a 2 metros (`temperature_2m`);
- Umidade relativa do ar (`relative_humidity_2m`).

Cada variável que ultrapassa o limite definido no código acrescenta 1 ponto à rota.

### Critérios de pontuação

| Variável | Condição para adicionar 1 ponto |
|---|---|
| Precipitação | Maior que 5 |
| Velocidade do vento | Maior que 30 |
| Rajadas de vento | Maior que 40 |
| Cobertura de nuvens | Maior que 80 |
| Temperatura | Maior que 35 |
| Umidade relativa | Maior que 90 |

### Classificação das rotas

A classificação é realizada de acordo com a pontuação obtida:

| Pontuação | Classificação |
|---|---|
| 0 a 1 | Favorável |
| 2 a 3 | Moderada |
| 4 a 6 | Desfavorável |

A rota recomendada é aquela que apresenta a menor pontuação entre as opções analisadas.

Caso duas ou mais rotas apresentem a mesma menor pontuação, todas são consideradas recomendadas.

**Observação:** os limites e a pontuação representam os critérios simplificados adotados neste projeto acadêmico. A classificação não substitui uma avaliação operacional ou aeronáutica de segurança de voo.

## 7. API Open-Meteo

O projeto utiliza a API Open-Meteo para obter previsões meteorológicas.

**Endereço da API:**

https://api.open-meteo.com/v1/forecast

São solicitadas informações meteorológicas por hora, considerando o fuso horário `America/Sao_Paulo`.

A implementação utiliza o parâmetro `forecast_days` com valor 16, de acordo com a configuração presente no código.

Não é necessária uma chave de API para a consulta utilizada neste projeto.

## 8. Integração com Google Sheets

Após realizar a análise das rotas, o programa envia os resultados para uma planilha do Google Sheets.

O envio é realizado por meio de uma aplicação publicada no Google Apps Script, utilizando uma requisição HTTP POST.

São enviados os seguintes dados:

- Data do registro;
- Horário do registro;
- Destino selecionado;
- Data da consulta meteorológica;
- Horário da consulta meteorológica;
- Nome de cada rota;
- Pontuação;
- Classificação;
- Indicação de rota recomendada.

A URL de implantação do Google Apps Script está configurada no arquivo `planilha.py`.

Para utilizar outra planilha ou outra implantação, é necessário atualizar essa URL e configurar corretamente o acesso à aplicação do Google Apps Script.

LINK DO GOOGLE SHEETS: https://docs.google.com/spreadsheets/d/1Eu7KzgsebE7vXatDbPlRtpqYHFZ1am_4Ru0LQ_Hfkuk/edit?usp=sharing

## 9. Instalação e execução

### Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python;
- Git;
- Um navegador web.

### 9.1. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/RGadelhaa/CPE--Projeto-Final.git
```

Entre na pasta do projeto:

```bash
cd CPE--Projeto-Final
```

### 9.2. Criar um ambiente virtual

**Windows:**

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

### 9.3. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

O arquivo `requirements.txt` deve conter as bibliotecas externas utilizadas:

```text
Flask
requests
```

O módulo `datetime` já faz parte da biblioteca padrão do Python, portanto não precisa ser instalado separadamente.

### 9.4. Executar a aplicação

Na pasta principal do projeto, execute:

```bash
python main.py
```

A aplicação será iniciada na porta 7045.

Abra o navegador e acesse:

http://127.0.0.1:7045/

## 10. Como utilizar

1. Acesse a aplicação pelo navegador.
2. Selecione o destino desejado.
3. Informe a data da consulta meteorológica.
4. Informe o horário desejado.
5. Envie o formulário para iniciar a análise.
6. Aguarde a consulta meteorológica das rotas cadastradas.
7. Visualize as pontuações, classificações e recomendações apresentadas na página.
8. Quando houver resultados, eles serão enviados automaticamente para o Google Sheets.

## 11. Considerações finais

O projeto foi desenvolvido como atividade final da disciplina Computação para Engenharia, com o objetivo de aplicar conceitos de programação em Python, organização de dados, estruturas de decisão, repetição, funções, integração com APIs e desenvolvimento de aplicações web.

A aplicação reúne diferentes ferramentas para consultar informações meteorológicas, comparar rotas e armazenar os resultados de maneira automatizada.

O desenvolvimento também proporcionou a aplicação prática de conceitos de lógica de programação, manipulação de dicionários, requisições HTTP e integração entre diferentes serviços.

---

**Universidade de Brasília (UnB)**  
**Computação para Engenharia — 2º Semestre de 2026**  
**Rafael Costa Gadelha**