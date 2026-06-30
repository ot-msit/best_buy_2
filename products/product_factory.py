from products.product import Product
from products.standard_product import StandardProduct
from products.limited_product import LimitedProduct
from products.nonstocked_product import NonStockedProduct

def create_product(kind: str, **kwargs) -> Product:
    factories = {
        "standard": StandardProduct,
        "nonstocked": NonStockedProduct,
        "limited": LimitedProduct,
    }

    if kind not in factories:
        raise ValueError(f"Unknown product type {kind}")

    return factories[kind](**kwargs)