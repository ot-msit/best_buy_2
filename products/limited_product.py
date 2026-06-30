from products.product import Product

class LimitedProduct(Product):

    def __init__(self, name: str, price: float, quantity: int, maximum: int):
        super().__init__(name, price)
        self._activate()
        self._set_quantity(quantity)
        self._maximum = maximum

    def show(self):
        """Prints a string that represents the product"""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}, Maximum: {self._maximum}"

    def quantity_check(self, amount: int) -> bool:
        if 0 < amount <= self.get_quantity() or amount > self._maximum:
            return True
        return False

    def buy(self, amount: int) -> float:
        """
        Buys a given quantity of the product.
        Returns the total price (float) of the purchase.
        Updates the quantity of the product.
        In case of a problem (when? think about it), raises an Exception.
        """
        if amount <= 0:
            raise ValueError("Quantity should not be negative or 0!")
        current_quantity = self.get_quantity()
        if amount > current_quantity or amount > self._maximum:
            raise ValueError("Amount not available!")
        self._set_quantity(current_quantity - amount)
        total = amount * self._get_price()
        return total
