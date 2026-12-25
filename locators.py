
from selenium.webdriver.common.by import By


class Locators:

    # Home Page
    HOME_HEADING = (By.TAG_NAME, "h1")
    MAKE_APPOINTMENT = (By.ID, "btn-make-appointment")

    # Side Menu
    MENU_TOGGLE = (By.ID, "menu-toggle")
    SIDEBAR = (By.ID, "sidebar-wrapper")
    HOME_LINK = (By.LINK_TEXT, "Home")
    HISTORY_LINK = (By.LINK_TEXT, "History")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")

    # Login Page
    USERNAME = (By.ID, "txt-username")
    PASSWORD = (By.ID, "txt-password")
    LOGIN_BUTTON = (By.ID, "btn-login")
    LOGIN_ERROR = (By.CSS_SELECTOR, "p.text-danger")

    # Appointment Page
    FACILITY = (By.ID, "combo_facility")
    READMISSION = (By.ID, "chk_hospotal_readmission")
    VISIT_DATE = (By.ID, "txt_visit_date")
    COMMENT = (By.ID, "txt_comment")
    BOOK_APPOINTMENT = (By.ID, "btn-book-appointment")

    # Confirmation Page
    CONFIRM_FACILITY = (By.ID, "facility")
    CONFIRM_READMISSION = (By.ID, "hospital_readmission")
    CONFIRM_PROGRAM = (By.ID, "program")
    CONFIRM_DATE = (By.ID, "visit_date")
    CONFIRM_COMMENT = (By.ID, "comment")
    GO_TO_HOMEPAGE = (By.LINK_TEXT, "Go to Homepage")
