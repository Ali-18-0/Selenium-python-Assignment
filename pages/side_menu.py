
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators import Locators


class SideMenu(BasePage):

    def open_menu(self):
        self.click(Locators.MENU_TOGGLE)
        self.wait.until(
            EC.visibility_of_element_located(Locators.SIDEBAR)
        )

    def click_home(self):
        self.open_menu()
        self.click(Locators.HOME_LINK)

    def click_history(self):
        self.open_menu()
        self.click(Locators.HISTORY_LINK)

    def click_logout(self):
        self.open_menu()
        self.click(Locators.LOGOUT_LINK)
