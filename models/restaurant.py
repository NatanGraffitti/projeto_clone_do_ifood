from typing import List
from models.product import Product
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

class Restaurant:
    _next_pk_restaurant = 1  # class variable to control the IDs (primary keys)

    def __init__(self, pk: int, email: str, password: str, restaurant_name: str, commission_percent: int, menu: List[Product], hashed:bool = False):
        if pk is not None:
            self._pk = pk
            if pk >= Restaurant._next_pk_restaurant:
                Restaurant._next_pk_restaurant = pk + 1
        else:
            self._pk = Restaurant._next_pk_restaurant
            Restaurant._next_pk_restaurant += 1
        self._email = email
        self.password = password
        self._commission_percent = 0
        self._commission_percent = commission_percent
        self._restaurant_name = restaurant_name
        self._menu = menu if menu else []
        
        if hashed:
            self._password = password
        else:
            self.password = password 

    @property
    def pk(self):
        return self._pk

# ----------------------------------------- #

    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, new_email:str):
        if not new_email or not new_email.strip():
            raise ValueError ("E-mail deve ser preenchido.")
        self._email = new_email.strip().lower()

# ----------------------------------------- #

    @property
    def password(self):
        return self._password
    @password.setter
    def password(self, new_password:str):
        if not new_password or not new_password.strip(): # no whitespace, tabs, or line breaks
            raise ValueError("A senha nao pode ficar vazia.")
        self._password = pwd_context.hash(new_password.strip())

    def check_password(self, password:str):
        return pwd_context.verify(password, self._password)

# ----------------------------------------- #

    @property 
    def commission_percent(self):   
        return self._commission_percent
    @commission_percent.setter
    def commission_percent(self, value:int):
        if value is None or value < 0:
            raise ValueError("A comissao escolhida deve ser um valor positivo.")
        self._commission_percent = value

# ----------------------------------------- #

    @property  
    def restaurant_name(self):  
        return self._restaurant_name
    @restaurant_name.setter
    def restaurant_name(self, new_restaurant_name:str):
        if not new_restaurant_name or not new_restaurant_name.strip(): # remove spaces at the beginning/end of the string
            raise ValueError("O nome do restaurante deve ser preenchido.")
        self._restaurant_name = new_restaurant_name.strip().lower() # enhance the space check and store in lowercase

# ----------------------------------------- #

    @property
    def menu(self):
        return self._menu   
    @menu.setter
    def menu(self, new_menu:list):
        if new_menu is None or not isinstance(new_menu, list):
            raise ValueError("O menu nao pode ser vazio, favor preencher.")
        self._menu = new_menu

    def delete_product(self, product_pk: int):
        self._menu = [product for product in self._menu if product.pk != product_pk]

    def __str__(self):
        return f'{self._restaurant_name}'