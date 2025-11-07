## ENGLISH VERSION
## Restaurant API Project

This project is an API for managing restaurants and their products, using FastAPI.
It allows creating restaurants, adding/removing products, updating commissions, and querying the data.

The commissions are based on percentages chosen by the restaurant at the time of creation and can be changed at any time.
There is a list of restaurants where the top spots are occupied by those paying the highest commission percentages,
which are directly deducted from the product prices. (The higher the commission paid, the greater the promotion of the place.)

## Environment Setup

# Python==3.13.7
1. Clone or download the project to your machine.
2. Create and activate the virtual environment:

To run the project:

````bash
# Windows

# Create the virtual environment:
python -m venv venv

# Activate it:
.\venv\Scripts\activate

# Install dependencies:
pip install -r requirements.txt

# Run the server:
uvicorn main:app --reload

# If you see the success message, just access:
http://127.0.0.1:8000/docs

# OR

Linux / macOS

# Create the virtual environment:
python3 -m venv venv

# Activate the virtual environment:
source venv/bin/activate

# Install dependencies:
pip install -r requirements.txt

# Run the server:
uvicorn main:app --reload

# If you see the success message, just access:
http://127.0.0.1:8000/docs

# In the terminal, type .\start.bat
````


## VERSÃO EM PORTUGUES
## Projeto de API de Restaurantes

Este projeto é uma API para gerenciamento de restaurantes e seus produtos, utilizando FastAPI.  
Ele permite criar restaurantes, adicionar/remover produtos, atualizar comissões e consultar os dados.

As comissões sao baseadas em porcentagens escolhidas pelo restaurante na criacao do mesmo, podendo ser alterada a qualquer momento.
Ha uma lista de restaurantes em que o topo e formado pelos que pagam maiores porcentagens de comissao, 
sendo essa descontada diretamente no valor dos produtos. (Quanto maior a comissao paga, maior a divulgacao do local.)

---

## Configuração do ambiente

# Python==3.13.7
1. Clone ou baixe o projeto para sua máquina.
2. Crie e ative a virtual environment:

Para executar o projeto:

````bash
# Windows

# Crie o ambiente virtual:
python -m venv venv

# ative-o
.\venv\Scripts\activate

# instale as dependências:
pip install -r requirements.txt

# execute o servidor:
uvicorn main:app --reload

# caso apareca a mensagem de sucesso e so acessar:
http://127.0.0.1:8000/docs

#OU

Linux / macOS

# crie a virtual environment:
python3 -m venv venv

# ative a virtual environment:
source venv/bin/activate

# instale as dependências:
pip install -r requirements.txt

# execute o servidor:
uvicorn main:app --reload

# caso apareca a mensagem de sucesso e so acessar:
http://127.0.0.1:8000/docs

# Pelo terminal digite .\start.bat

````

