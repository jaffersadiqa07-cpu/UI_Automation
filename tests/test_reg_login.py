import pytest

from pages import register_page
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utils.data_generator import generate_user
from utils.register_user import create_and_register_user
from utils.test_data_user import InvalidUser

@pytest.mark.positive
def test_user_registration(driver):
    user = create_and_register_user(driver)

@pytest.mark.positive
def test_user_login(driver):
    user = create_and_register_user(driver)
    login_page = LoginPage(driver)
    login_page.logout()
    driver.get("https://practice.automationtesting.in/my-account/")
    login_page.login(user["email"], user["password"])
    assert login_page.is_logged_in()

@pytest.mark.negative
def test_error_message_invalid_password(driver):
    login_page = LoginPage(driver)
    driver.get("https://practice.automationtesting.in/my-account/")
    login_page.login(InvalidUser['email'], InvalidUser['inv_password'])
    assert login_page.is_error_logged_in()

@pytest.mark.negative
def test_error_message_invalid_user(driver):
    login_page = LoginPage(driver)
    driver.get("https://practice.automationtesting.in/my-account/")
    login_page.login(InvalidUser['inv_name'], InvalidUser['inv_password'])
    assert login_page.is_error_logged_in()




