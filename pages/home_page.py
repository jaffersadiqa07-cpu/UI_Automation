from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    SHOP_LINK = (By.LINK_TEXT, "Shop")
    FIRST_PRODUCT = (By.CSS_SELECTOR, ".products .product:first-child a.button")
    VIEW_BASKET = (By.XPATH,"//a[text()='View Basket']")

    def navigate_to_shop(self):
        self.click(self.SHOP_LINK)

    def add_first_product_to_cart(self):
        self.is_visible(self.FIRST_PRODUCT)
        self.click(self.FIRST_PRODUCT)

    def verify_basket(self):
        return self.is_visible(self.VIEW_BASKET)
