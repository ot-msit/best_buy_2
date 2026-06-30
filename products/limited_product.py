from products.product import Product

class LimitedProduct(Product):

    def __init__(self, name: str, price: float, quantity: int, maximum: int):
        super().__init__(name, price)
        self._activate()
        self._set_quantity(quantity)
        self._maximum = maximum
        self.__in_basket = False

    def show(self):
        """Prints a string that represents the product"""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}, Maximum: {self._maximum}"

    def buy(self, quantity: int) -> float:
        """
        Buys a given quantity of the product.
        Returns the total price (float) of the purchase.
        Updates the quantity of the product.
        In case of a problem (when? think about it), raises an Exception.
        """
        if self.__in_basket:
            raise ValueError("Already in basket!")
        if quantity <= 0:
            raise ValueError("Quantity should not be negative or 0!")
        current_quantity = self.get_quantity()
        if quantity > current_quantity or quantity > self._maximum:
            raise ValueError("Amount not available!")
        self._set_quantity(current_quantity - quantity)
        total = quantity * self._get_price()
        self.__in_basket = True
        return total
