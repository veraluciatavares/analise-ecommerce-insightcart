# InsightCart - Pipeline de Dados e Análise de E-commerce


## Sobre o projeto

Este projeto tem como objetivo construir uma pipeline de dados de um e-commerce, realizando extração, transformação, armazenamento e análise dos dados.

O projeto foi desenvolvido simulando um cenário real de Engenharia de Dados e Análise de Dados.


## Objetivos

- Construir uma pipeline ETL utilizando Python
- Realizar tratamento e validação dos dados
- Armazenar os dados em PostgreSQL
- Criar análises utilizando SQL
- Gerar indicadores de negócio


## Tecnologias utilizadas

- Python
- Pandas
- PostgreSQL
- SQL
- SQLAlchemy
- Git/GitHub


## Arquitetura do projeto


Dados brutos (CSV)

↓

Tratamento com Pandas

↓

Validação da qualidade dos dados

↓

Carga no PostgreSQL

↓

Análises SQL


## Estrutura do projeto



## Pipeline de dados

A pipeline realiza:

1. Extração dos dados
2. Tratamento das colunas de data
3. Remoção de duplicados
4. Validação da qualidade
5. Carga dos dados no PostgreSQL


## Qualidade dos dados

Resultados encontrados:

- Registros analisados: 99.441
- Colunas analisadas: 8
- Duplicados encontrados: 0


## Principais indicadores


### Status dos pedidos

- 97,02% dos pedidos foram entregues


### Logística

- Tempo médio de entrega: 12,09 dias

- Entregas no prazo: 91,88%

- Entregas atrasadas: 8,12%


## Análises SQL realizadas

Foram desenvolvidas consultas para:

- Status dos pedidos
- Percentual por status
- Pedidos entregues x não entregues
- Tempo médio de entrega
- Análise de atrasos
- Evolução mensal dos pedidos


## Como executar o projeto


Criar ambiente virtual:

python -m venv venv

pip install -r requirements.txt

python Pipeline/01_orders_pipeline.py



