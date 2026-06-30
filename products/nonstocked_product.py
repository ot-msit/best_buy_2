from products.product import Product

class NonStockedProduct(Product):

    def __init__(self, name: str, price: float):
        """ Initializes a NonStockedProduct """
        super().__init__(name, price)
        self._activate()
        self.quantity = 0

    def __str__(self):
        """Prints a string that represents the product"""
        promotion = self.get_promotion()
        promotion_text = promotion.get_title() if promotion else ""
        return f"{self.name}, Price: ${self.price}{promotion_text}"

    def quantity_check(self, amount: int) -> bool:
        """ Checks if amount is available - nonstocked product, always true"""
        return True

    def buy(self, amount: int) -> float:
        """ Buys a product, calculate price and promotion if set """
        promotion = self.get_promotion()
        if promotion:
            total = promotion.apply_promotion(self._get_price(), amount)
        else:
            total = amount * self._get_price()
        return total
