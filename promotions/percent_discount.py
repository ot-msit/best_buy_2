from promotions.promotion import Promotion

class PercentDiscount(Promotion):

    def __init__(self, title, percent):
        super().__init__(title)
        if percent <= 0 or percent >= 100:
            raise ValueError("Promotion percent must be between 0 and 100!")
        self.promotion_percent = percent

    def apply_promotion(self, price, amount):
        total = price * amount * (100 - self.promotion_percent) / 100
        return total