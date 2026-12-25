import pytest
from selenium import webdriver

import settings
from ui.booking import BookingForm, Receipt
from ui.portal import Portal


@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    for flag in ("--incognito", "--disable-notifications", "--window-size=1366,900"):
        options.add_argument(flag)

    chrome = webdriver.Chrome(options=options)
    chrome.get(settings.BASE_URL)
    yield chrome
    chrome.quit()


@pytest.fixture
def portal(browser):
    return Portal(browser)


@pytest.fixture
def form(browser):
    return BookingForm(browser)


@pytest.fixture
def receipt(browser):
    return Receipt(browser)


@pytest.fixture
def signed_in(portal, form):
    """Login karke booking form tak pohanchata hai."""
    portal.start_booking()
    portal.sign_in()
    form.visible(form.BRANCH)
    return portal


@pytest.fixture
def book(signed_in, form):
    """Default values ke saath booking; jo chaho override karo."""
    def _book(**changes):
        details = {
            "branch": settings.BRANCHES[-1],
            "plan": "Medicaid",
            "repeat": True,
            "visit_date": settings.future_date(),
            "note": settings.NOTE,
        }
        details.update(changes)
        form.submit(**details)
        return details

    return _book
