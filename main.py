from fastapi import FastAPI, HTTPException
from database.db import DB
from models.product import Product
from models.restaurant import Restaurant
from database.repository import repository
import traceback
import re

app = FastAPI()

db = DB()

@app.get("/routes")
def list_routes():
    return [
        {"path": r.path, "methods": list(r.methods)}
        for r in app.routes
    ]

@app.get("/")
def root():
    return {"message": "Servidor funcionando!"}

@app.post("/restaurants")
def create_restaurant(email: str, password: str, restaurant_name: str, commission: float):
    """
    API 1: Creates a single restaurant, save on the database, and send message if everything is ok, else return a HTTP 400 Bad Request
    """    
    validate_email(email)
    validate_password(password)
    validate_name(restaurant_name)
    validate_commission_percent(commission)

    email = email.lower()
    
    existing = repository.get_restaurant_by_email(email)
    if existing:
        raise HTTPException(status_code=409, detail="Já existe um restaurante com este e-mail.")

    new_restaurant = Restaurant(
        email=email.lower(),
        password=password,
        restaurant_name=restaurant_name,
        commission_percent=commission,
    )

    try:
        db.create_restaurant(new_restaurant)
    except Exception as e:
        print("\nERRO AO CRIAR RESTAURANTE")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Erro interno no servidor.")

    return {
        "message": "Restaurante criado com sucesso",
        "id": new_restaurant.pk
    }

def validate_name(restaurant_name: str):
    if len(restaurant_name.strip()) <= 10:
        raise HTTPException(status_code=400, detail="O nome do restaurante deve ter mais de 10 caracteres")

def validate_email(email: str):
    if not re.match(r"^[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-z]+$", email):
        raise HTTPException(status_code=400, detail="E-mail inválido")

def validate_password(password: str):
    if len(password) < 5:
        raise HTTPException(status_code=400, detail="Sua senha deve ter no minimo 5 caracteres, refaça por favor.")
    if not any(caractere.islower() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve ter pelo menos uma letra minúscula.")
    if not any(caractere.isupper() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve ter pelo menos uma letra maiúscula.")
    if not any(caractere.isdigit() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve conter pelo menos um número.")

def validate_commission_percent(commission_percent: float):
    if commission_percent < 0:
        raise HTTPException(status_code=400, detail="A comissão deve ser um valor positivo.")

@app.post("/restaurants/menu")
def add_product(email: str, password: str, name: str, price: float): 
    restaurant = db.get_restaurant(email, password)
    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorretos")

    if len(name.strip()) <= 4:
        raise HTTPException(status_code=400, detail="Nome do produto deve ter mais de 4 caracteres")
    if price <= 0:
        raise HTTPException(status_code=400, detail="Preço deve ser maior que 0")

    product = Product(product_name=name, price=price)
    db.add_product(restaurant["id"], product)

    return {
        "message": f"Produto {name} adicionado!",
        "product_id": product.pk
    }

@app.delete("/restaurants/menu")
def delete_product(email: str, password: str, product_id: int):
    restaurant = db.get_restaurant(email, password)
    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto")
    
    cursor = db.conn.cursor()
    cursor.execute(
        "DELETE FROM products WHERE id = ? AND restaurant_id = ?",
        (product_id, restaurant["id"])
    )
    db.conn.commit()

    if cursor.rowcount > 0:
        return {"message": f"Produto {product_id} deletado!"}
    
    raise HTTPException(status_code=404, detail="Produto não encontrado ou não pertence a este restaurante.")

@app.get("/restaurants/menu")
def list_products(email: str, password: str):
    restaurant = db.get_restaurant(email, password)
    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto")

    products = db.get_menu(restaurant["id"])
    return {"menu": products}

@app.get("/restaurants")
def get_restaurants_list():
    restaurants = db.get_restaurants()
    restaurants.sort(key=lambda r: (-r.commission_percent, r.restaurant_name.lower()))

    return [
        {
            "id": r.pk,
            "email": r.email,
            "restaurant_name": r.restaurant_name,
            "commission_percent": r.commission_percent,
            "menu_count": len(r.menu)
        }
        for r in restaurants
    ]

@app.patch("/restaurants")
def update_commission(email: str, password: str, commission: float):
    restaurant = db.get_restaurant(email, password)

    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto")

    success = db.update_commission(restaurant["id"], commission)
    if not success:
        raise HTTPException(status_code=500, detail="Erro ao atualizar a comissão")

    return {"message": f"Comissão atualizada para {commission}% com sucesso!"}
