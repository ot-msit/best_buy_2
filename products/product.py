from abc import ABC, abstractmethod
from promotions.promotion import Promotion

class Product(ABC):
    """Represents a store product"""

    def __init__(self, name: str, price: float):
        """ Initiator (constructor) method. """
        if name == "":
            raise ValueError("Product should not be empty")
        self.name = name
        if price < 0:
            raise ValueError("Price should not be negative!")
        self.price = price
        self.active = True
        self.promotion = None

    def _set_quantity(self, quantity: int):
        """
        Setter function for quantity.
        If quantity reaches 0, deactivates the product.
        Assumption: active product if quantity > 0
        """
        if quantity < 0:
            raise ValueError("Quantity should not be negative!")
        self.quantity = quantity
        if quantity == 0 and self.is_active():
            self._deactivate()
        elif quantity > 0 and not self.is_active():
            self._activate()

    def get_quantity(self) -> int:
        """Getter function for quantity. Returns the quantity(int)."""
        return self.quantity

    def _activate(self):
        """Activates the product."""
        self.active = True

    def _deactivate(self):
        """Deactivates the product."""
        self.active = False

    def is_active(self) -> bool:
        """
        Getter function for active.
        Returns True if the product is active, otherwise False.
        """
        return self.active

    def _get_price(self) -> float:
        """Getter function for price."""
        return self.price

    def get_name(self) -> str:
        """Getter function for name."""
        return self.name

    def set_promotion(self, promotion: Promotion):
        """Setter function for promotion."""
        self.promotion = promotion

    def get_promotion(self) -> Promotion:
        """Getter function for promotion."""
        return self.promotion

    @abstractmethod
    def quantity_check(self, amount: int) -> bool:
        pass

    @abstractmethod
    def __str__(self):
        """Prints a string that represents the product"""
        pass

    @abstractmethod
    def buy(self, quantity: int) -> float:
        """
        Buys a given quantity of the product.
        Returns the total price (float) of the purchase.
        Updates the quantity of the product.
        In case of a problem (when? think about it), raises an Exception.
        """
        pass