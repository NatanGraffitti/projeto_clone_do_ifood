import json
from pathlib import Path
from models.product import Product
from models.restaurant import Restaurant

class DB:
    # locations where the data will be stored (currently in JSON)
    DATABASE_PATH = Path("database")
    RESTAURANTS_FILE = DATABASE_PATH / "restaurants.json"

    ''' 
    Constructor that will create a dictionary in memory to store the restaurants, with 
    RESTAURANTS as the key containing a list to hold objects. This skeleton is later 
    converted to JSON using save_data().
    '''
    def __init__(self, add_fake_data=False):
        self.DATABASE_PATH.mkdir(exist_ok=True)
        self.DATABASE = {'RESTAURANTS': []}
        self.last_restaurant_id = 0
        self.last_product_id = 0  

        self.load_data()
        
        # addition of fake data when the JSON is empty or lost, below are the data to be added for testing, receiving unique IDs
        if add_fake_data or not self.DATABASE['RESTAURANTS']:
            self.__setup_tables()
            self.save_data()

    def load_data(self):
        """ 
        Load data from the JSON, read the restaurants and their menus, create objects 
        and add them to memory, and finally update the used IDs.
        """

        if not self.RESTAURANTS_FILE.exists():
            return
        
        try:
            with open(self.RESTAURANTS_FILE, "r", encoding="utf-8") as file: # UTF conversion to special characters
                data = json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            data = []

        for restaurant_data in data:
            menu = [Product(**product_data) for product_data in restaurant_data.get("menu", [])]
            restaurant = Restaurant(
                pk=restaurant_data["pk"], 
                email=restaurant_data["email"],
                password=restaurant_data["password"], 
                restaurant_name=restaurant_data["restaurant_name"],
                commission_percent=restaurant_data["commission_percent"], 
                menu=menu,
                hashed=True
            )
            self.DATABASE["RESTAURANTS"].append(restaurant)

            self.last_restaurant_id = max(self.last_restaurant_id, restaurant.pk) 
            # This variable ensures that the last ID will always be the highest existing one (preventing duplicates)
            for product in menu:
                self.last_product_id = max(self.last_product_id, product.pk) # The same logic applies to products, generating a unique ID for each one

    def save_data(self):    
        """
        Convert the objects to a dictionary, ensuring the folder exists, and save them with accents and 
        special characters to correctly and nicely save in JSON
        """ 
        
        self.DATABASE_PATH.mkdir(exist_ok=True) #aqui garante que a pasta exista

        data = []
        for restaurant in self.DATABASE["RESTAURANTS"]:
            menu_data = [{
                "pk": product.pk, 
                "product_name": product.product_name,
                "price": product.price } for product in restaurant.menu]
            
            data.append({
                "pk": restaurant.pk, 
                "email": restaurant.email, 
                "password": restaurant.password, 
                "restaurant_name": restaurant.restaurant_name, 
                "commission_percent": restaurant.commission_percent, 
                "menu": menu_data
            })

        try: 
            with open(self.RESTAURANTS_FILE, "w", encoding="utf-8") as file: # modo escrita, substitui o conteudo anterior pelo novo (sem garbage)
                json.dump(data, file, indent=4, ensure_ascii=False)          # utf para caracteres especiais, ensure para ç e acentos
        except Exception as e:
            raise Exception(f"Erro ao salvar os dados: {e}")

    def __setup_tables(self):
        self.DATABASE['RESTAURANTS'] = [
            Restaurant(
                pk=self._next_restaurant_id(), 
                email='rest1@rest.com', password='password', restaurant_name='My Restaurant', commission_percent=10,
                menu=[
                    Product(pk=self._next_product_id(), product_name='Pizza Queijo', price=30),
                    Product(pk=self._next_product_id(), product_name='Pizza Calabresa', price=45),
                ]
            ),
            Restaurant(
                pk=self._next_restaurant_id(), 
                email='rest2@rest.com', password='password', restaurant_name='Best Restaurant', commission_percent=7,
                menu=[]
            )
        ]
        
    def _next_restaurant_id(self):
        self.last_restaurant_id +=1
        return self.last_restaurant_id
    
    def _next_product_id(self):
        self.last_product_id +=1
        return self.last_product_id

    """ CRUD and login checking for duplicates by email """

    def create_restaurant(self, restaurant: Restaurant):
   
        if any(rest.email == restaurant.email for rest in self.DATABASE['RESTAURANTS']):
            raise ValueError("Já existe um restaurante com este mesmo e-mail, favor escolher outro para poder prosseguir.")
        
        restaurant._pk = self._next_restaurant_id()
        self.DATABASE['RESTAURANTS'].append(restaurant)
        self.save_data()
        return restaurant

    def login(self, email: str, password: str):
        user = self.get_user(email)
        return user is not None and user.check_password(password)

    def get_user(self, email: str):
        for restaurant in self.DATABASE['RESTAURANTS']:
            if restaurant.email == email:
                return restaurant
        return None

    def delete_user(self, email: str):
        restaurant = self.get_user(email)
        if restaurant:
            self.DATABASE['RESTAURANTS'].remove(restaurant)
            self.save_data() 
            return True
        return False
    
    def delete_product(self, restaurant: Restaurant, product_pk: int):
        product = next((p for p in restaurant.menu if p.pk == product_pk), None)
        if not product:
            raise ValueError("Produto não encontrado.")
        restaurant.delete_product(product_pk)
        self.save_data()
    
    def get_restaurants(self):
        return self.DATABASE['RESTAURANTS']

    def get_restaurant(self, email: str, password: str):
        for restaurant in self.DATABASE['RESTAURANTS']:
            if restaurant.email == email and restaurant.check_password(password):
                return restaurant
        return None
