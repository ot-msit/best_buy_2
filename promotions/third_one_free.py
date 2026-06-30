from promotions.promotion import Promotion

class ThirdOneFree(Promotion):
    """Third One Free Promotion"""

    def apply_promotion(self, price, amount):
        """Apply the promotion to the price"""
        total = 0
        for i in range(amount):
            if (i + 1) % 3 == 0:
                continue
            else:
                total += price
        return total
