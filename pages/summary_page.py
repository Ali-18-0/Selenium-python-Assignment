
from pages.base_page import BasePage
from locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class SummaryPage(BasePage):

    def get_facility(self):
        return self.get_text(Locators.CONFIRM_FACILITY)

    def get_readmission(self):
        return self.get_text(Locators.CONFIRM_READMISSION)

    def get_program(self):
        return self.get_text(Locators.CONFIRM_PROGRAM)

    def get_visit_date(self):
        return self.get_text(Locators.CONFIRM_DATE)

    def get_comment(self):
        return self.get_text(Locators.CONFIRM_COMMENT)

    def go_to_homepage(self):
        self.click(Locators.GO_TO_HOMEPAGE)

    def get_title(self):
        heading = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(), 'Appointment Confirmation')]")
            )
        )
        return heading.text