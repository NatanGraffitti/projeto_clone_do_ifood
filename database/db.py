import sqlite3
from pathlib import Path
from models.restaurant import Restaurant
from models.product import Product

DATABASE_FILE = Path("database/repository.db")

class DB:
    ''' 
    simple database handler for Restaurants and Products
    '''
    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_FILE, check_same_thread=False)  # connects to the database.db file and allows to be used in multiple parts of the code
        self.conn.row_factory = sqlite3.Row  # access the column by name
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS restaurants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                restaurant_name TEXT NOT NULL,
                commission_percent REAL NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant_id INTEGER NOT NULL,
                product_name TEXT NOT NULL,
                price REAL NOT NULL,
                FOREIGN KEY(restaurant_id) REFERENCES restaurants(id) ON DELETE CASCADE
            )
        """)
        self.conn.commit()

    def create_restaurant(self, restaurant: Restaurant):
        try:
            self.cursor.execute("""
                INSERT INTO restaurants (email, password, restaurant_name, commission_percent) VALUES (?, ?, ?, ?)
            """, (restaurant.email, restaurant.password, restaurant.restaurant_name, restaurant.commission_percent))
            self.conn.commit()
            restaurant.pk = self.cursor.lastrowid
            return restaurant.pk
        except sqlite3.IntegrityError:
            raise ValueError("Já existe um restaurante com este e-mail.")
        
    def get_restaurants(self):
        self.cursor.execute("""
            SELECT * FROM restaurants
            ORDER BY
                CASE WHEN commission_percent = 0 THEN 1 ELSE 0 END,
                commission_percent DESC,
                restaurant_name ASC
        """)
        rows = self.cursor.fetchall()
        restaurants = []
        for row in rows:
            self.cursor.execute("SELECT * FROM products WHERE restaurant_id = ?", (row["id"],))
            products_rows = self.cursor.fetchall()
            menu = [Product(product_name=p["product_name"], price=p["price"], pk=p["id"]) for p in products_rows]
            r = Restaurant.from_db(
                pk=row["id"],
                email=row["email"],
                password=row["password"],
                restaurant_name=row["restaurant_name"],
                commission_percent=row["commission_percent"],
                menu=menu,
            )
            restaurants.append(r)
        return restaurants

    def get_menu(self, restaurant_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM products WHERE restaurant_id = ?", (restaurant_id,))
        return [dict(row) for row in cursor.fetchall()]

    def get_restaurant_by_email(self, email: str):
        self.cursor.execute("SELECT * FROM restaurants WHERE email = ?", (email.lower(),))
        row = self.cursor.fetchone()

        if not row:
            return None

        # Carregar menu do restaurante (necessário para o from_db)
        self.cursor.execute(
            "SELECT * FROM products WHERE restaurant_id = ?",
            (row["id"],)
        )
        products = self.cursor.fetchall()

        menu = [
            Product(
                pk=p["id"],
                product_name=p["product_name"],
                price=p["price"]
            )
            for p in products
        ]

        return Restaurant.from_db(
            pk=row["id"],
            email=row["email"],
            password=row["password"],
            restaurant_name=row["restaurant_name"],
            commission_percent=row["commission_percent"],
            menu=menu
        )

    def get_restaurant_by_pk(self, pk: int):
        self.cursor.execute("SELECT * FROM restaurants WHERE id = ?", (pk,))
        row = self.cursor.fetchone()
        if not row:
            return None
        self.cursor.execute("SELECT * FROM products WHERE restaurant_id = ?", (pk,))
        products = self.cursor.fetchall()
        menu = [Product(pk=p["id"], product_name=p["product_name"], price=p["price"]) for p in products]
        return Restaurant.from_db(
            pk=row["id"],
            email=row["email"],
            password=row["password"],
            restaurant_name=row["restaurant_name"],
            commission_percent=row["commission_percent"],
            menu=menu
        )

    def update_restaurant(self, restaurant: Restaurant):
        self.cursor.execute("""
            UPDATE restaurants
            SET email = ?, password = ?, restaurant_name = ?, commission_percent = ?
            WHERE id = ?
        """, (restaurant.email, restaurant.password, restaurant.restaurant_name, restaurant.commission_percent, restaurant.pk))
        self.conn.commit()

    def delete_restaurant(self, pk: int):
        self.cursor.execute("DELETE FROM restaurants WHERE id = ?", (pk,))
        self.conn.commit()

    def add_product(self, restaurant_id: int, product: Product):
        self.cursor.execute("SELECT COUNT(*) FROM products WHERE restaurant_id = ? AND LOWER(product_name) = ?", (restaurant_id, product.product_name.lower()))
        if self.cursor.fetchone()[0] > 0:
            raise ValueError("Já existe um produto com esse nome no menu.")
        self.cursor.execute("INSERT INTO products (restaurant_id, product_name, price) VALUES (?, ?, ?)", (restaurant_id, product.product_name, product.price))
        self.conn.commit()
        product.pk = self.cursor.lastrowid
        return product

    def delete_product(self, restaurant_id: int, product_id: int):
        self.cursor.execute("SELECT id FROM products WHERE id = ? AND restaurant_id = ?", (product_id, restaurant_id))
        result = self.cursor.fetchone()
        if not result:
            raise ValueError("Produto não encontrado ou não pertence a este restaurante.")
        self.cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        self.conn.commit()

    def list_products(self, restaurant_id: int):
        self.cursor.execute("SELECT * FROM products WHERE restaurant_id = ?", (restaurant_id,))
        rows = self.cursor.fetchall()
        return [Product(pk=r["id"], product_name=r["product_name"], price=r["price"]) for r in rows]

    def update_commission(self, restaurant_id: int, new_percent: float):
        try:
            self.cursor.execute("UPDATE restaurants SET commission_percent = ? WHERE id = ?", (new_percent, restaurant_id))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao atualizar comissão: {e}")
            return False

    def get_restaurant(self, email: str, password: str):
        self.cursor.execute("""
            SELECT * FROM restaurants WHERE email = ? AND password = ?
        """, (email.lower(), password))
        row = self.cursor.fetchone()
        return row

db = DB()
