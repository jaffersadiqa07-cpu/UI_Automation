from utils.data_generator import generate_user
from pages.register_page import RegisterPage

def create_and_register_user(driver):
    """
    Creates a new user with Faker and registers them.
    Returns the user dictionary (email, password, etc.)
    """
    user = generate_user()
    register_page = RegisterPage(driver)
    driver.get("https://practice.automationtesting.in/my-account/")
    register_page.register(user["email"], user["password"])
    assert register_page.is_registered_successfully()
    return user
