import pytest
from pages.login_page import LoginPage
from config.config import BASE_URL
from utils.data_loader import load_test_data

login_data = load_test_data("test_data/login_data.json")

@pytest.mark.smoke
@pytest.mark.parametrize("data", login_data)
def test_login(driver, data):

    login_page = LoginPage(driver)

    login_page.open(BASE_URL)

    login_page.login(data["username"], data["password"])

    assert "Swag" in driver.title