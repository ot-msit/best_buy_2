from products.product import Product

class StandardProduct(Product):

    def __init__(self, name: str, price: float, quantity: int):
        """ Initializes a StandardProduct """
        super().__init__(name, price)
        self._activate()
        self._set_quantity(quantity)

    def __str__(self):
        """Prints a string that represents the product"""
        promotion = self.get_promotion()
        promotion_text = promotion.get_title() if promotion else ""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}{promotion_text}"

    def quantity_check(self, amount: int) -> bool:
        """ Checks if amount is available """
        if 0 < amount <= self.get_quantity():
            return True
        return False

    def buy(self, amount: int) -> float:
        """ Buys a product, calculate price and promotion if set, updates quantity """
        if amount < 0:
            raise ValueError("Quantity should not be negative!")
        current_quantity = self.get_quantity()
        if amount > current_quantity:
            raise ValueError("Amount not available!")
        promotion = self.get_promotion()
        if promotion:
            total = promotion.apply_promotion(self._get_price(), amount)
        else:
            total = amount * self._get_price()
        self._set_quantity(current_quantity - amount)
        return total
