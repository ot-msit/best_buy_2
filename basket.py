class Basket:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item):
        self.items.remove(item)

    def has_items(self):
        return len(self.items) != 0

    def clear_all(self):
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

