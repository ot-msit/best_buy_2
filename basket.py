from products.product import Product


class Basket:
    """Basket class"""

    def __init__(self):
        """The basket constructor"""
        self.items = []

    def add_item(self, item: Product):
        """Adds an item to the basket - checks if item is already in basket (limited products)"""
        item_name = item.get_name()
        if self.has_items():
            for item in self.items:
                if item.get_name() == item_name:
                    raise ValueError("Item already exists")
        self.items.append(item)

    def remove_item(self, item):
        """Removes an item from the basket"""
        self.items.remove(item)

    def has_items(self):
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

