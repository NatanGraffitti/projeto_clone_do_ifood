from fastapi import FastAPI
from fastapi import HTTPException
from database.db import DB
from models.product import Product
from models.restaurant import Restaurant
import re

app = FastAPI()

@app.get("/routes")
def list_routes():
    route_info = []
    for route in app.routes:
        methods = list(route.methods)
        path = route.path
        route_info.append({"path": path, "methods": methods})
    return route_info

@app.get("/")
def root():
    return {"message": "Servidor funcionando!"}
DATABASE = DB(add_fake_data=True)

@app.post("/restaurants")
def create_restaurant(email: str, password: str, restaurant_name: str, commission_percent: float):
    """
    API 1: Creates a single restaurant, save in the database with name 'DATABASE', and return a JSON answer with the status and infos.
    """    
    existing_emails = [restaurant.email.lower() for restaurant in DATABASE.get_restaurants()]

    try:
        validate_email(email, existing_emails)
        validate_password(password)
        validate_name(restaurant_name)
        validate_commission_percent(commission_percent)

        new_restaurant = Restaurant(
            pk=None,
            email=email.lower(),
            password=password,
            restaurant_name=restaurant_name,
            commission_percent=commission_percent,
            menu=[]
        )            
    except (HTTPException, ValueError) as e:
        raise HTTPException(status_code=400, detail=str(e))

    DATABASE.create_restaurant(new_restaurant)
    return {
        "message": "Restaurante criado com sucesso",
        "restaurant": {
            "id": new_restaurant.pk,
            "email": new_restaurant.email,
            "restaurant_name": new_restaurant.restaurant_name,
            "commission": new_restaurant.commission_percent,
            "menu": new_restaurant.menu
        }
    }

#validations
def validate_name(restaurant_name: str):
    if len(restaurant_name.strip()) <= 10:
        raise HTTPException(status_code=400, detail="O nome do restaurante deve ter mais de 10 caracteres")

def validate_email(email: str, existing_emails: list):
    if not re.match(r"^[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-z]+$", email):
        raise HTTPException(status_code=400, detail="E-mail inválido")
    if email.lower() in existing_emails:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")
    
def validate_password(password: str):
    if len(password) < 5:
        raise HTTPException(status_code=400, detail="Sua senha deve ter no minimo 5 caracteres, refaça por favor.")
    if not any(caractere.islower() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve ter pelo menos uma letra minúscula.")
    if not any(caractere.isupper() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve ter pelo menos uma letra maiúscula.")
    if not any(caractere.isdigit() for caractere in password):
        raise HTTPException(status_code=400, detail="A senha deve ter pelo menos um número.")
    
def validate_commission_percent(commission_percent: float):
    if commission_percent < 0:
        raise HTTPException(status_code=400, detail="A comissão deve ser um valor positivo.")

# ----------------------------------------- #

@app.post("/restaurants/menu")
def add_product(email: str, password: str, name: str, price: str): 
    """
    API 2: Creates a product for a restaurant, check the input, and if something is wrong return an error mesage.
    """
    try:
        price = float(price.replace(",", "."))
    except ValueError:
        raise HTTPException(status_code=400, detail="Preço inválido. Use número com ponto ou vírgula.")

    restaurant = DATABASE.get_restaurant(email, password)
    if restaurant is None:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto, digite novamente.")
    if len(name.strip()) <= 4:
        raise HTTPException(status_code=400, detail="O nome do produto deve ter mais de 4 caracteres")
    if any(product.product_name.lower() == name.lower() for product in restaurant.menu):
        raise HTTPException(status_code=400, detail="Produto com esse nome já existe no menu")
    if price <= 0:
        raise HTTPException(status_code=400, detail="O preço do produto deve ser maior que 0")

    new_product_id = DATABASE._next_product_id()
    restaurant.menu.append(Product(pk=new_product_id, product_name=name, price=price))

    DATABASE.save_data() 
    return {
    "message": f"Produto {name} adicionado com sucesso!",
    "product": {
        "name": name,
        "price": round(price, 2)
    }
}

# ----------------------------------------- #

@app.delete("/restaurants/menu")
def delete_product(email: str, password: str, product_id: int):
    """
    API 3: Deletes a product for a given restaurant, or returns a error message if the restaurant or product is not found.
    """
    restaurant = DATABASE.get_restaurant(email, password)
    if restaurant is None:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto, digite novamente.")
    
    product_excluded = next((product for product in restaurant.menu if product.pk == product_id), None)
    if not product_excluded:
        raise HTTPException(status_code=404, detail="Produto não encontrado.")
    
    restaurant.delete_product(product_id)
    DATABASE.save_data()

    return {"message": f"Produto ID: {product_id} removido com sucesso!"}

# ----------------------------------------- #

@app.get("/restaurants/menu")
def list_products(email: str, password: str):
    """
    API Extra: Lists all products from a restaurant with both full price and net price (after commission).
    """
    restaurant = DATABASE.get_restaurant(email, password)
    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto.")

    if not restaurant.menu:
        raise HTTPException(status_code=404, detail="Nenhum produto encontrado no menu.")
    
    DATABASE.save_data() 
    return [
        {
            "product_name": product.product_name,
            "preco": round(product.price, 2)
            #,"valor_liquido": round(product.commission_percent_or_net_revenue(restaurant.commission_percent), 2)
        }
        for product in restaurant.menu
    ]

def restaurant_to_dict(restaurant: Restaurant):
    """
    Convert a Restaurant object into a dictionary serializable by FastAPI 
    """
    DATABASE.save_data() 
    return {
        "pk": restaurant.pk,
        "email": restaurant.email,
        "restaurant_name": restaurant.restaurant_name,
        "commission_percent": restaurant.commission_percent,
        "menu": [
            {"pk": product.pk, "product_name": product.product_name, "price": product.price} 
            for product in restaurant.menu
        ]
    }

# ----------------------------------------- #

@app.get("/restaurants")
def get_restaurants_list():
    """
    API 4: List all restaurants sorted from the highest to the lowest commission in JSON, else returns an error status code.
    """
    restaurants = DATABASE.get_restaurants()

    if not restaurants:
        raise HTTPException(status_code=404, detail="Nenhum restaurante encontrado.")
    
    restaurants.sort(key=lambda r: (-r.commission_percent, r.restaurant_name.lower()))
    # the list is sorted from highest to lowest commission; if two commissions are equal, the tie is broken by alphabetical order of the restaurant name

    DATABASE.save_data() 
    return [
        {
            "id": r.pk,
            "email": r.email,
            "restaurant_name": r.restaurant_name,
            "commission_percent": r.commission_percent,  
            "menu_count": len(r.menu)  
        }
        for r in restaurants ]

# ----------------------------------------- #

@app.patch("/restaurants")
def update_commission(email: str, password: str, commission_percent: float):
    """
    API 5: Updates a commission of a restaurant
    """
   
    restaurant = DATABASE.get_restaurant(email, password)
    if not restaurant:
        raise HTTPException(status_code=401, detail="E-mail ou senha incorreto.")
    
    validate_commission_percent(commission_percent)
    restaurant.commission_percent = commission_percent 
    DATABASE.save_data() 
    return {
        "message": "Comissão atualizada com sucesso",
        "restaurant_id": restaurant.pk,
        "commission_percent": commission_percent
    }