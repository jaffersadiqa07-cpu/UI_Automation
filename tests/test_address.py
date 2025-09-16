import time

import pytest
from pages.address_page import AddressPage
from utils.register_user import create_and_register_user
from utils.test_data_address import Address

@pytest.mark.positive
def test_add_billing_address(driver):
    user = create_and_register_user(driver)
    address_page = AddressPage(driver)
    driver.get("https://practice.automationtesting.in/my-account/edit-address/billing/")
    address = {
        "first_name": Address['first_name'],
        "last_name": Address['last_name'],
        "company": "Automation Ltd",
        "phone": Address['phone'],
        "address": Address['address_1'],
        "city": Address['city'],
        "state": Address['state'],
        "postcode": Address['postcode']
    }
    address_page.add_billing_address(address)
    assert address_page.verify_billing_address(address)

@pytest.mark.negative
def test_add_address_with_missing_fields(driver):
    user = create_and_register_user(driver)
    address_page = AddressPage(driver)
    driver.get("https://practice.automationtesting.in/my-account/edit-address/billing/")
    address = {
        "first_name": "",
        "last_name": Address['last_name'],
        "company": "",
        "phone": "",
        "address": "",
        "city": "",
        "state": "",
        "postcode": ""
    }
    address_page.add_billing_address(address)
    assert address_page.is_error_displayed()
