from promotions.promotion import Promotion
from promotions.percent_discount import PercentDiscount
from promotions.second_half_price import SecondHalfPrice
from promotions.third_one_free import ThirdOneFree

def create_promotion(kind: str, **kwargs) -> Promotion:
    factories = {
        "second_half": SecondHalfPrice,
        "third_one_free": ThirdOneFree,
        "percent_discount": PercentDiscount,
    }

    if kind not in factories:
        raise ValueError(f"Unknown promotion type {kind}")

    return factories[kind](**kwargs)