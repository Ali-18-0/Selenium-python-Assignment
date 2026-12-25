
from datetime import datetime, timedelta

from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators import Locators


class AppointmentPage(BasePage):

    def select_facility(self, facility):
        element = self.wait.until(
            EC.element_to_be_clickable(Locators.FACILITY)
        )
        Select(element).select_by_visible_text(facility)

    def get_facilities(self):
        element = self.wait.until(
            EC.presence_of_element_located(Locators.FACILITY)
        )
        dropdown = Select(element)
        return [
            option.text
            for option in dropdown.options
            if option.text.strip()
        ]

    def set_readmission(self, value):
        checkbox = self.wait.until(
            EC.element_to_be_clickable(Locators.READMISSION)
        )

        if checkbox.is_selected() != value:
            checkbox.click()

    def select_program(self, program):
        locator = (
            "id",
            f"radio_program_{program.lower()}"
        )
        self.click(locator)

    def enter_visit_date(self, days_offset):
        visit_date = datetime.today() + timedelta(days=days_offset)
        formatted_date = visit_date.strftime("%d/%m/%Y")
        self.enter_text(Locators.VISIT_DATE, formatted_date)

    def enter_comment(self, comment):
        self.enter_text(Locators.COMMENT, comment)

    def book_appointment(self):
        self.click(Locators.BOOK_APPOINTMENT)

    def complete_appointment(self, data):
        self.select_facility(data["facility"])
        self.set_readmission(data["readmission"])
        self.select_program(data["program"])
        self.enter_visit_date(data["visit_days_offset"])
        self.enter_comment(data["comment"])
        self.book_appointment()
