"""Home, login aur side menu."""
from selenium.webdriver.common.by import By

from settings import SECRET, USER
from ui.screen import Screen


class Portal(Screen):
    START = (By.ID, "btn-make-appointment")
    NAME = (By.ID, "txt-username")
    KEY = (By.ID, "txt-password")
    SIGN_IN = (By.ID, "btn-login")
    ALERT = (By.CSS_SELECTOR, "p.text-danger")
    BURGER = (By.ID, "menu-toggle")
    DRAWER = (By.ID, "sidebar-wrapper")

    def start_booking(self):
        self.tap(self.START)

    def sign_in(self, user=USER, secret=SECRET):
        self.fill(self.NAME, user)
        self.fill(self.KEY, secret)
        self.tap(self.SIGN_IN)

    def alert_text(self):
        return self.read(self.ALERT)

    def menu(self, item):
        self.tap(self.BURGER)
        self.visible(self.DRAWER)
        self.tap((By.LINK_TEXT, item))
