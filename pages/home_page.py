
from pages.base_page import BasePage
from locators import Locators


class HomePage(BasePage):

    def is_appointment_button_visible(self):
        return self.is_displayed(Locators.MAKE_APPOINTMENT)

    def click_appointment(self):
        self.click(Locators.MAKE_APPOINTMENT)
