from abc import ABC, abstractmethod

class Promotion(ABC):
    """Abstract base class for promotions"""

    def __init__(self, title: str):
        """Initialize the promotion class"""
        if title == "":
            raise ValueError("Promotion title should not be empty")
        self.promotion_title = title

    def get_title(self) -> str:
        """Return the title of the promotion"""
        return " - " + self.promotion_title

    @abstractmethod
    def apply_promotion(self, price: float, amount: int) -> float:
        """Apply the promotion to the price"""
        pass
