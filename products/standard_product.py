from products.product import Product

class StandardProduct(Product):

    def __init__(self, name: str, price: float, quantity: int):
        super().__init__(name, price)
        self._activate()
        self._set_quantity(quantity)

    def show(self):
        """Prints a string that represents the product"""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}"

    def quantity_check(self, amount: int) -> bool:
        if 0 < amount <= self.get_quantity():
            return True
        return False

    def buy(self, quantity: int) -> float:
        """
        Buys a given quantity of the product.
        Returns the total price (float) of the purchase.
        Updates the quantity of the product.
        In case of a problem (when? think about it), raises an Exception.
        """
        if quantity < 0:
            raise ValueError("Quantity should not be negative!")
        current_quantity = self.get_quantity()
        if quantity > current_quantity:
            raise ValueError("Amount not available!")
        self._set_quantity(current_quantity - quantity)
        total = quantity * self._get_price()
        return total
