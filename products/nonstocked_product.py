from products.product import Product

class NonStockedProduct(Product):

    def __init__(self, name: str, price: float):
        super().__init__(name, price)
        self._activate()
        self.quantity = 0

    def show(self):
        """Prints a string that represents the product"""
        return f"{self.name}, Price: ${self.price}"

    def quantity_check(self, amount: int) -> bool:
        return True

    def buy(self, amount: int) -> float:
        total = amount * self._get_price()
        return total
