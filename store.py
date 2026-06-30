from products.product import Product
from promotions.promotion import Promotion

class Store:
    """The store - handles products (add, remove, etc.) and promotions"""

    def __init__(self, products: list[Product] | None = None):
        """Constructor. Starts with the given product list or empty if none is given."""
        self.products: list[Product] = list(products) if products is not None else []

    def add_product(self, product: Product):
        """Adds a product to the store."""
        if product not in self.products:
            self.products.append(product)

    def remove_product(self, product: Product):
        """Removes a product from store."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Returns how many items are in the store in total."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[Product]:
        """Returns all products in the store that are active."""
        active_products = [product for product in self.products if product.is_active()]
        sorted_products = sorted(active_products, key=lambda product: product.get_name())
        return sorted_products

    def show_product_list(self):
        """show the product list with an index"""
        print("---------------------------------------------")
        if not self.products:
            print("No products available")
        else:
            for index, product in enumerate(self.get_all_products(), start=1):
                print(f"{index}. {product.show()}")
        print("---------------------------------------------")

    def find_product(self, product_answer: int) -> Product:
        """Finds a product from the store."""
        for index, product in enumerate(self.get_all_products(), start=1):
            if product_answer == index:
                return product
        raise ValueError("Product not available!")

    def product_in_store(self, product_answer: str) -> int:
        """Validate that the input is a number within the available product range."""
        if not product_answer.isdigit():
            raise ValueError("\nPlease enter a number")
        product_answer_int = int(product_answer)
        if not 0 < product_answer_int <= len(self.get_all_products()):
            raise ValueError("\nProduct not available")
        return product_answer_int  # reduce by 1 for index (starts counting at 0)

    def product_amount_available(self, product_amount: str, product: Product) -> int:
        """Validate that the input is a number within the available quantity range."""
        if not product_amount.isdigit():
            raise ValueError("\nPlease enter a number")
        product_amount_int = int(product_amount)
        if not 0 < product_amount_int:
            raise ValueError("Quantity should not be negative or 0!")
        if product.quantity_check(product_amount_int):
            return product_amount_int
        raise ValueError("\nNot available in this quantity")

    def add_promotion(self, promotion: Promotion, product: Product):
        """Adds a promotion to a product."""
        product.set_promotion(promotion)
