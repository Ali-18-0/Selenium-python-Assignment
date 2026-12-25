
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def enter_text(self, locator, text):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.text

    def is_displayed(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.is_displayed()

    
    def get_title(self):

        def get_heading_text(driver):
            try:
                headings = driver.find_elements(By.TAG_NAME, "h2")

                if headings:
                   text = headings[0].text
                   if text:
                      return text

                heading = driver.find_element(By.TAG_NAME, "h1")
                return heading.text if heading.text else False

            except StaleElementReferenceException:
                return False

        return self.wait.until(get_heading_text)

