from products.product import Product

class NonStockedProduct(Product):

    def __init__(self, name: str, price: float):
        super().__init__(name, price)
        self._activate()
        self.quantity = 0

    def show(self):
        """Prints a string that represents the product"""
        return f"{self.name}, Price: ${self.price}"

    def buy(self, quantity: int) -> float:
        """
        Buys a given quantity of the product.
        Returns the total price (float) of the purchase.
        Updates the quantity of the product.
        In case of a problem (when? think about it), raises an Exception.
        """
        if quantity <= 0:
            raise ValueError("Quantity should not be negative or 0!")
        total = quantity * self._get_price()
        return total
