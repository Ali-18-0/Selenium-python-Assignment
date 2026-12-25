
import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.appointment_page import AppointmentPage
from pages.summary_page import SummaryPage
from pages.history_page import HistoryPage
from pages.side_menu import SideMenu


# TC-101: Valid Login
def test_valid_login(driver, test_data):
    HomePage(driver).click_appointment()

    LoginPage(driver).valid_login(test_data)

    assert AppointmentPage(driver).get_title() == test_data["appointment_title"]


# TC-102: Invalid Login
def test_invalid_login(driver, test_data):
    HomePage(driver).click_appointment()

    login = LoginPage(driver)
    login.invalid_login(test_data)

    assert login.get_error_message() == test_data["login_error"]


# TC-103: Valid Username with Wrong Password
def test_wrong_password(driver, test_data):
    HomePage(driver).click_appointment()

    login = LoginPage(driver)
    login.login(test_data["username"], test_data["invalid_password"])

    assert login.get_error_message() == test_data["login_error"]


# TC-104: Appointment Requires Login
def test_appointment_requires_login(driver, test_data):
    HomePage(driver).click_appointment()

    assert LoginPage(driver).get_title() == test_data["login_title"]


# TC-105: Logout
def test_logout(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    SideMenu(driver).click_logout()

    assert HomePage(driver).get_title() == test_data["home_title"]


# TC-106: Facilities Dropdown List
def test_facilities_dropdown(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)

    assert appointment.get_facilities() == test_data["facilities"]


# TC-107: Selected Facility in Confirmation
@pytest.mark.parametrize(
    "facility",
    [
        "Tokyo CURA Healthcare Center",
        "Hongkong CURA Healthcare Center",
        "Seoul CURA Healthcare Center"
    ]
)
def test_selected_facility(driver, test_data, facility):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.select_facility(facility)
    appointment.set_readmission(test_data["readmission"])
    appointment.select_program(test_data["program"])
    appointment.enter_visit_date(test_data["visit_days_offset"])
    appointment.enter_comment(test_data["comment"])
    appointment.book_appointment()

    assert SummaryPage(driver).get_facility() == facility


# TC-108: Selected Healthcare Program
@pytest.mark.parametrize("program", ["Medicare", "Medicaid", "None"])
def test_selected_program(driver, test_data, program):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.select_program(program)
    appointment.select_facility(test_data["facility"])
    appointment.set_readmission(test_data["readmission"])
    appointment.enter_visit_date(test_data["visit_days_offset"])
    appointment.book_appointment()

    assert SummaryPage(driver).get_program() == program


# TC-109: Readmission Yes/No
@pytest.mark.parametrize("readmission", [True, False])
def test_readmission_status(driver, test_data, readmission):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.select_facility(test_data["facility"])
    appointment.set_readmission(readmission)
    appointment.select_program(test_data["program"])
    appointment.enter_visit_date(test_data["visit_days_offset"])
    appointment.book_appointment()

    expected = "Yes" if readmission else "No"

    assert SummaryPage(driver).get_readmission() == expected


# TC-110: Visit Date in Confirmation
def test_visit_date(driver, test_data):
    from datetime import datetime, timedelta

    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.complete_appointment(test_data)

    expected_date = (
        datetime.today() + timedelta(
            days=test_data["visit_days_offset"]
        )
    ).strftime("%d/%m/%Y")

    summary = SummaryPage(driver)

    assert summary.get_visit_date() == expected_date


# TC-111: Comment in Confirmation
def test_comment(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.complete_appointment(test_data)

    assert SummaryPage(driver).get_comment() == test_data["comment"]


# TC-112: All Appointment Details

def test_all_appointment_details(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.complete_appointment(test_data)

    summary = SummaryPage(driver)

    expected_readmission = (
        "Yes" if test_data["readmission"] else "No"
    )

    assert summary.get_facility() == test_data["facility"]
    assert summary.get_readmission() == expected_readmission
    assert summary.get_program() == test_data["program"]
    assert summary.get_comment() == test_data["comment"]

    from datetime import datetime, timedelta

    expected_date = (
        datetime.today() + timedelta(
            days=test_data["visit_days_offset"]
        )
    ).strftime("%d/%m/%Y")

    assert summary.get_visit_date() == expected_date



# TC-113: Visit Date Required
def test_visit_date_required(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    appointment = AppointmentPage(driver)
    appointment.select_facility(test_data["facility"])
    appointment.select_program(test_data["program"])
    appointment.book_appointment()

    assert AppointmentPage(driver).get_title() == test_data["appointment_title"]


# TC-114: Go to Homepage from Confirmation
def test_go_to_homepage(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    AppointmentPage(driver).complete_appointment(test_data)
    SummaryPage(driver).go_to_homepage()

    assert driver.title == test_data["home_title"]


# TC-115: History Page
def test_history_page(driver, test_data):
    HomePage(driver).click_appointment()
    LoginPage(driver).valid_login(test_data)

    SideMenu(driver).click_history()

    assert HistoryPage(driver).is_history_page_opened()


# TC-116: Page Titles
def test_page_titles(driver, test_data):
    assert HomePage(driver).get_title() == test_data["home_title"]

    HomePage(driver).click_appointment()
    assert LoginPage(driver).get_title() == test_data["login_title"]

    LoginPage(driver).valid_login(test_data)
    assert AppointmentPage(driver).get_title() == test_data["appointment_title"]

    AppointmentPage(driver).complete_appointment(test_data)
    assert SummaryPage(driver).get_title() == test_data["summary_title"]
