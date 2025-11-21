from typing import List
from models.product import Product
import re

class Restaurant:
    def __init__(self, email: str, password: str, restaurant_name: str, commission_percent: float, menu: List[Product] = None, pk: int = None):
        self.pk = pk 
        self.email = email
        self.password = password
        self.restaurant_name = restaurant_name
        self.commission_percent = commission_percent
        self.menu = menu if menu else []

    @classmethod
    def from_db(cls, pk, email, password, restaurant_name, commission_percent, menu):
        """
        Create a Restaurant object based on data
        """
        return cls(
            email=email,
            password=password,
            restaurant_name=restaurant_name,
            commission_percent=commission_percent,
            menu=menu,
            pk=pk
        )

# ----------------------------------------- #

    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, new_email:str):
        if not new_email or not new_email.strip():
            raise ValueError ("E-mail deve ser preenchido.")
        email = new_email.strip().lower()
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{1,}$"
        if not re.match(pattern, email):
            raise ValueError("E-mail inválido. Deve estar no formato nome@dominio.com.")
        
        self._email = email
# ----------------------------------------- #

    @property
    def password(self):
        return self._password
    @password.setter
    def password(self, new_password:str):
        if not new_password or not new_password.strip(): # no whitespace, tabs, or line breaks
            raise ValueError("A senha nao pode ficar vazia.")
        pwd = new_password.strip()
        if len(pwd) < 5:
            raise ValueError("A senha deve ter pelo menos 5 caracteres.")
        if not any(c.islower() for c in pwd):
            raise ValueError("A senha deve conter pelo menos uma letra minúscula.")
        if not any(c.isupper() for c in pwd):
            raise ValueError("A senha deve conter pelo menos uma letra maiúscula.")
        if not any(c.isdigit() for c in pwd):
            raise ValueError("A senha deve conter pelo menos um número.")

        self._password = pwd

# ----------------------------------------- #

    @property 
    def commission_percent(self):   
        return self._commission_percent
    @commission_percent.setter
    def commission_percent(self, value:float):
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
        if len(new_restaurant_name.strip()) <= 10:
            raise ValueError("O nome do restaurante deve ter mais de 10 caracteres.")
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
        return f"{self._restaurant_name} (comissão: {self._commission_percent}%)"