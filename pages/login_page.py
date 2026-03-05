from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    username_input = (By.ID, "user-name")
    password_input = (By.ID, "password")
    login_button = (By.ID, "login-button")
    error_message = (By.XPATH, "//h3[@data-test='error']")

    def enter_username(self, username):
        self.logger.info("Entering username")
        element = self.wait_utils.wait_for_element_visible(self.username_input)
        element.send_keys(username)

    def enter_password(self, password):
        self.logger.info("Entering password")
        element = self.wait_utils.wait_for_element_visible(self.password_input)
        element.send_keys(password)

    def click_login(self):
        self.logger.info("Clicking login button")
        element = self.wait_utils.wait_for_element_clickable(self.login_button)
        element.click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
         element = self.wait_utils.wait_for_element_visible(self.error_message)
         return element.text