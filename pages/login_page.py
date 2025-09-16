from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.NAME, "login")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    ERROR_MSG = (By.CSS_SELECTOR, "ul.woocommerce-error")

    def login(self, username, password):
        self.is_visible(self.USERNAME)
        self.type(self.USERNAME, username)
        self.is_visible(self.PASSWORD)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def is_logged_in(self):
        return self.is_visible(self.LOGOUT_LINK)

    def logout(self):
        self.click(self.LOGOUT_LINK)

    def is_error_logged_in(self):
        return self.is_visible(self.ERROR_MSG)
