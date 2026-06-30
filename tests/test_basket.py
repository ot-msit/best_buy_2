import pytest
from basket import Basket
from products.product_factory import create_product
from store import Store

def test_add_limited_products_more_than_once():
    # create limited products
    prod1 = create_product("limited", name="Product 1", price=10, quantity=10, maximum=1)
    prod2 = create_product("limited", name="Product 2", price=10, quantity=10, maximum=1)
    # new store instance
    store = Store()
    # new basket
    basket = Basket()
    # add products to store
    store.add_product(prod1)
    store.add_product(prod2)
    # choose product 1
    product_number = store.product_in_store("1")
    product = store.find_product(product_number)
    quantity = store.product_amount_available("1", product)
    basket.add_item((product, quantity))
    assert basket.has_items() == True
    # choose product 2 - again a limited product, but different one -> should be ok
    product_number = store.product_in_store("2")
    product = store.find_product(product_number)
    quantity = store.product_amount_available("1", product)
    basket.add_item((product, quantity))
    assert basket.has_items() == True
    # choose product 2 - again a limited product, but the same again -> should be not ok
    with pytest.raises(ValueError):
        basket.add_item((product, quantity))


