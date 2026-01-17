import pytest
from pages.login_page import LoginPage

@pytest.mark.order(1)
@pytest.mark.parametrize(
    "username,password",
    [
        ("standard_user", "wrong_password"),
        ("locked_out_user", "secret_sauce"),
    ]
)
def test_login_invalid_user(driver, username, password):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)
    assert login_page.is_error_displayed()

@pytest.mark.order(2)
def test_login_valid_user(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url
