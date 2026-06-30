from products.product import Product

class LimitedProduct(Product):

    def __init__(self, name: str, price: float, quantity: int, maximum: int):
        """ Initializes a LimitedProduct """
        super().__init__(name, price)
        self._activate()
        self._set_quantity(quantity)
        self._maximum = maximum

    def __str__(self):
        """Prints a string that represents the product"""
        promotion = self.get_promotion()
        promotion_text = promotion.get_title() if promotion else ""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}, Maximum: {self._maximum}{promotion_text}"

    def quantity_check(self, amount: int) -> bool:
        """ Checks if amount is available """
        if 0 < amount <= self.get_quantity() and amount <= self._maximum:
            return True
        return False

    def buy(self, amount: int) -> float:
        """ Buys a product, calculate price and promotion if set, updates quantity """
        if amount <= 0:
            raise ValueError("Quantity should not be negative or 0!")
        current_quantity = self.get_quantity()
        if amount > current_quantity or amount > self._maximum:
            raise ValueError("Amount not available!")
        promotion = self.get_promotion()
        if promotion:
            total = promotion.apply_promotion(self._get_price(), amount)
        else:
            total = amount * self._get_price()
        self._set_quantity(current_quantity - amount)
        return total
