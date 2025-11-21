class Product:
    _next_pk_product = 1  

class Product:
    def __init__(self, product_name, price, pk=None):
        self.product_name = product_name
        self.price = price
        self.pk = pk

    @property
    def pk(self):
        return self._pk
    @pk.setter
    def pk(self, value):
        self._pk = value

# ----------------------------------------- #

    @property
    def product_name(self):
        return self._product_name.strip()
    @product_name.setter
    def product_name(self, new_product_name: str):
        if not isinstance(new_product_name, str) or not new_product_name.strip():
            raise ValueError("Nome do produto nao deve ficar vazio, favor preencher.")
        if len(new_product_name.strip()) <= 4:
            raise ValueError("Nome do produto deve ter mais de 4 caracteres.")
        self._product_name = new_product_name.strip()

# ----------------------------------------- #

    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, new_price: float):
        if not isinstance(new_price, (int, float)) or new_price <= 0:
            raise ValueError("Preço deve ser maior que zero, favor refazer.")
        self._price = new_price

    def commission_percent_or_net_revenue(self, commission_percent: float):
        return self.price * (1 - commission_percent / 100) # conversion from percentage to fraction (1 = 100% - 0.value = value%)

    def __str__(self):
        return f"O produto {self._product_name} tem o valor de R${self._price:.2f}"