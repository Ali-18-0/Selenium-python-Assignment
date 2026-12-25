
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class LoginPage(BasePage):

    def login(self, username, password):
        self.enter_text(Locators.USERNAME, username)
        self.enter_text(Locators.PASSWORD, password)
        self.click(Locators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(Locators.LOGIN_ERROR)

    def valid_login(self, data):
        self.login(data["username"], data["password"])

        self.wait.until(
        EC.visibility_of_element_located(Locators.FACILITY)
    )

    def invalid_login(self, data):
        self.login(
            data["invalid_username"],
            data["invalid_password"]
        )
