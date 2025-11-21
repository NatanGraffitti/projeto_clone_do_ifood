## ENGLISH VERSION
## Restaurant API Project

This project is an API for managing restaurants and their products, using FastAPI.
It allows creating restaurants, adding/removing products, updating commissions, and querying the data.

The commissions are based on percentages chosen by the restaurant at the time of creation and can be changed at any time.
There is a list of restaurants where the top spots are occupied by those paying the highest commission percentages,
which are directly deducted from the product prices. (The higher the commission paid, the greater the promotion of the place.)

## Environment Setup

### Viewing the Database (Optional)

To easily view the tables and data in the database (`database.db`), you can use the **SQLite Viewer** extension in VS Code:

1. Open VS Code and go to **Extensions**.
2. Search for **SQLite** or **SQLite Viewer** and install it.
3. Right-click on the file `database/database.db` → **Open Database**.
4. Explore the **Tables**, **Data**, and **Structure** tabs to see the records and columns.

# Python==3.13.7
1. Clone or download the project to your machine.
2. Create and activate the virtual environment:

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

----------------------------------------------------------------------------------------------------------------------------------------------------

## VERSÃO EM PORTUGUES
## Projeto de API de Restaurantes

Este projeto é uma API para gerenciamento de restaurantes e seus produtos, utilizando FastAPI.  
Ele permite criar restaurantes, adicionar/remover produtos, atualizar comissões e consultar os dados.

As comissões sao baseadas em porcentagens escolhidas pelo restaurante na criacao do mesmo, podendo ser alterada a qualquer momento.
Ha uma lista de restaurantes em que o topo e formado pelos que pagam maiores porcentagens de comissao, 
sendo essa descontada diretamente no valor dos produtos. (Quanto maior a comissao paga, maior a divulgacao do local.)

---

## Configuração do ambiente

### Visualizando o banco de dados (opcional)

Para facilitar a visualização das tabelas e dados do banco (`database.db`), você pode usar a extensão **SQLite Viewer** no VS Code:

1. Abra o VS Code e vá em **Extensions**.
2. Busque por **SQLite** ou **SQLite Viewer** e instale.
3. Clique com o botão direito no arquivo `database/database.db` → **Open Database**.
4. Acesse as abas **Tables**, **Data** e **Structure** para ver os registros e colunas.

# Python==3.13.7
1. Clone ou baixe o projeto para sua máquina.
2. Crie e ative a virtual environment:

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

