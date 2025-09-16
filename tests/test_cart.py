import time
from threading import Thread

import pytest
from pages.home_page import HomePage
from pages.cart_page import CartPage

@pytest.mark.positive
def test_add_and_delete_product(driver):
    home = HomePage(driver)
    cart = CartPage(driver)

    home.navigate_to_shop()
    home.add_first_product_to_cart()
    home.verify_basket()
    cart.navigate_to_cart()
    assert cart.verify_product_added()

    cart.remove_product()
    assert cart.verify_cart_empty()
