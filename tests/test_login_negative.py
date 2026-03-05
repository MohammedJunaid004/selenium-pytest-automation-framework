import pytest
from pages.login_page import LoginPage
from config.config import BASE_URL


@pytest.mark.regression
def test_invalid_login(driver):

    login_page = LoginPage(driver)

    login_page.open(BASE_URL)

    login_page.login("locked_out_user", "secret_sauce")

    error = login_page.get_error_message()

    assert "Sorry" in error