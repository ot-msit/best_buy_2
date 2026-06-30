from promotions.promotion import Promotion

class SecondHalfPrice(Promotion):
    """SecondHalfPrice promotion class"""

    def apply_promotion(self, price, amount):
        """Apply the promotion to the price"""
        total = 0
        for i in range(amount):
            if (i + 1) % 2 == 0:
                total += price/2
            else:
                total += price
        return total