from products.limited_product import LimitedProduct
from products.product import Product


class Basket:
    """Basket class"""

    def __init__(self):
        """The basket constructor"""
        self.items = []

    def add_item(self, item: tuple[Product, int]):
        """Adds an item to the basket - checks if item is already in basket (limited products)"""
        product, quantity = item
        if self.has_items() and isinstance(product, LimitedProduct):
            product_name = product.get_name()
            for basket_item in self.items:
                basket_product, basket_quantity = basket_item
                if basket_product.get_name() == product_name:
                    raise ValueError("Item already exists")
        self.items.append(item)

    def remove_item(self, item: tuple[Product, int]):
        """Removes an item from the basket"""
        self.items.remove(item)

    def has_items(self) -> bool:
        """Checks if the basket has any items"""
        return len(self.items) != 0

    def clear_all(self):
        """Clears the basket"""
        self.items = []

    def order(self) -> float:
        """
        Gets a list of tuples, where each tuple has 2 items:
        Product (Product class) and quantity (int).
        Buys the products and returns the total price of the order.
        """
        total = 0.0
        for product, quantity in self.items:
            total += product.buy(quantity)
        return total

