import pytest
from products.product_factory import create_product
from store import Store


def test_add_products_to_store():
    prod1 = create_product("standard", name="Product 1", price=10, quantity=100)
    prod2 = create_product("standard", name="Product 2", price=5, quantity=50)
    prod3 = create_product("limited", name="Product 3", price=2, quantity=100, maximum=2)
    prod4 = create_product("nonstocked", name="Product 4", price=20)
    store = Store()
    store.add_product(prod1)
    store.add_product(prod2)
    store.add_product(prod3)
    store.add_product(prod4)
    assert store.find_product(1) == prod1




