from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):
    EMAIL = (By.ID, "reg_email")
    PASSWORD = (By.ID, "reg_password")
    REGISTER_BUTTON = (By.NAME, "register")
    LOGOUT = (By.LINK_TEXT, "Logout")

    def register(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.REGISTER_BUTTON)

    def is_registered_successfully(self):
        return self.is_visible(self.LOGOUT)

    def logout(self):
        self.click(self.LOGOUT)
