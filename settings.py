"""Test data aur expected values, sab ek jagah."""
from datetime import date, timedelta

BASE_URL = "https://katalon-demo-cura.herokuapp.com/"
TIMEOUT = 30

# CURA demo site ka public test account
USER = "John Doe"
SECRET = "ThisIsNotAPassword"
BAD_USER = "wrong_user"
BAD_SECRET = "wrong_pass"
LOGIN_FAILED = "Login failed! Please ensure the username and password are valid."

HEADINGS = {
    "home": "CURA Healthcare Service",
    "login": "Login",
    "booking": "Make Appointment",
    "receipt": "Appointment Confirmation",
    "history": "History",
}

BRANCHES = [f"{city} CURA Healthcare Center" for city in ("Tokyo", "Hongkong", "Seoul")]
PLANS = ["Medicare", "Medicaid", "None"]
NOTE = "Booked through an automated UI check"
DAYS_AHEAD = 7


def future_date(days=DAYS_AHEAD):
    return (date.today() + timedelta(days=days)).strftime("%d/%m/%Y")
