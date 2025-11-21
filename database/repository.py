from database.db import db
from models.restaurant import Restaurant
from models.product import Product

class Repository:
    """
    
    """
    def create_restaurant(self, restaurant: Restaurant):
        return db.create_restaurant(restaurant)

    def get_restaurants(self):
        return db.get_restaurants()

    def get_restaurant_by_pk(self, pk: int):
        return db.get_restaurant_by_pk(pk)

    def get_restaurant_by_email(self, email: str):
        return db.get_restaurant_by_email(email)

    def update_restaurant(self, restaurant: Restaurant):
        db.update_restaurant(restaurant)
        return True

    def delete_restaurant(self, pk: int):
        db.delete_restaurant(pk)
        return True

    """ products """
    def add_product(self, restaurant_id: int, product: Product):
        return db.add_product(restaurant_id, product)

    def delete_product(self, restaurant_id: int, product_pk: int):
        db.delete_product(restaurant_id, product_pk)
        return True

    def list_products(self, restaurant_id: int):
        return db.list_products(restaurant_id)

    """ authentication """
    def authenticate(self, email: str, password: str):
        restaurant = db.get_restaurant_by_email(email)
        if not restaurant:
            return None

        # compare the password
        if restaurant.password != password:
            return None

        return restaurant

    """ commission """
    def update_commission(self, restaurant_id: int, value: float):
        return db.update_commission(restaurant_id, value)

repository = Repository()