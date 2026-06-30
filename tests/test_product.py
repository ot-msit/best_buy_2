import pytest
from products.product_factory import create_product

def test_create_standard_product():
    product = create_product("standard", name="MacBook Air M2", price=1450, quantity=100)
    assert product.get_name() == "MacBook Air M2"
    assert product._get_price() == 1450
    assert product.get_quantity() == 100
    assert product.is_active() is True

def test_create_invalid_standard_product():
    with pytest.raises(ValueError):
        create_product("standard", name="", price=1450, quantity=100)

def test_create_nonstock_product():
    product = create_product("nonstocked", name="Windows License", price=125)
    assert product.get_name() == "Windows License"
    assert product._get_price() == 125
    assert product.get_quantity() == 0
    assert product.is_active() is True

def test_product_is_set_inactive_if_quantity_zero():
    product = create_product("standard", name="MacBook Air M2", price=1450, quantity=100)
    assert product.is_active() is True
    product._set_quantity(0)
    assert product.is_active() is False

def test_product_is_bought_and_quantity_changed():
    product = create_product("standard", name="MacBook Air M2", price=1450, quantity=100)
    total = product.buy(50)
    assert product.get_quantity() == 50
    assert total == 72500

def test_product_too_many_bought():
    product = create_product("standard", name="MacBook Air M2", price=1450, quantity=100)
    assert product.is_active() is True
    assert product.get_quantity() == 100
    with pytest.raises(ValueError):
        product.buy(150)


