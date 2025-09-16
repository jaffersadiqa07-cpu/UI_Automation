from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    PRODUCT = (By.CSS_SELECTOR, ".cart_item")
    REMOVE_BUTTON = (By.CLASS_NAME, "remove")
    EMPTY_CART = (By.CSS_SELECTOR, "p.cart-empty")
    CART = ( By.ID,"wpmenucartli" )


    def verify_product_added(self):
        return self.is_visible(self.PRODUCT)

    def remove_product(self):
        self.click(self.REMOVE_BUTTON)

    def navigate_to_cart(self):
        self.is_visible(self.CART)
        self.click(self.CART)

    def verify_cart_empty(self):
        return self.is_visible(self.EMPTY_CART)
