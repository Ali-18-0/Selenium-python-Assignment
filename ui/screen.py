from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from settings import TIMEOUT


class Screen:
    """Har screen ke common actions."""

    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, TIMEOUT)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def tap(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        box = self.visible(locator)
        box.clear()
        box.send_keys(value)

    def read(self, locator):
        return self.visible(locator).text

    def shows_heading(self, title):
        xpath = f"//*[self::h1 or self::h2][normalize-space()='{title}']"
        return self.visible((By.XPATH, xpath)).is_displayed()
