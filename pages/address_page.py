from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AddressPage(BasePage):
    FIRST_NAME = (By.ID, "billing_first_name")
    LAST_NAME = (By.ID, "billing_last_name")
    COMPANY = (By.ID, "billing_company")
    PHONE = (By.ID, "billing_phone")
    ADDRESS = (By.ID, "billing_address_1")
    CITY = (By.ID, "billing_city")
    STATE = (By.ID, "billing_state")
    POSTCODE = (By.ID, "billing_postcode")
    SAVE_BUTTON = (By.NAME, "save_address")
    SUCCESS_MSG = (By.CSS_SELECTOR, "div.woocommerce-message")
    ERROR_MSG = (By.CSS_SELECTOR, "ul.woocommerce-error")

    def add_billing_address(self, address):
        self.type(self.FIRST_NAME, address["first_name"])
        self.type(self.LAST_NAME, address["last_name"])
        self.type(self.COMPANY, address["company"])
        self.type(self.PHONE, address["phone"])
        self.type(self.ADDRESS, address["address"])
        self.type(self.CITY, address["city"])
        #self.type(self.STATE, address["state"])
        self.type(self.POSTCODE, address["postcode"])
        self.click(self.SAVE_BUTTON)

    def verify_billing_address(self, address):
        return self.is_visible(self.SUCCESS_MSG)

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MSG)
