import pytest
from pages.login_page import LoginPage
from pages.add_remove_page import AddRemovePage

BASE_URL = "https://the-internet.herokuapp.com"

def test_successful_login(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login").login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_message()

def test_invalid_password(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login").login("tomsmith", "WrongPassword")
    assert "Your password is invalid!" in page.get_flash_message()

def test_empty_fields(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login").login("", "")
    assert "Your username is invalid!" in page.get_flash_message()

def test_successful_logout(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login").login("tomsmith", "SuperSecretPassword!")
    page.logout()
    assert "You logged out of the secure area!" in page.get_flash_message()

def test_add_element(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    assert page.get_delete_buttons_count() == 0
    page.add_element()
    assert page.get_delete_buttons_count() == 1

def test_add_three_elements(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    page.add_element().add_element().add_element()
    assert page.get_delete_buttons_count() == 3

def test_delete_last_element(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    page.add_element().add_element().add_element()
    page.delete_element()
    assert page.get_delete_buttons_count() == 2