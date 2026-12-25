"""Login, logout aur navigation."""
import pytest

from settings import BAD_SECRET, BAD_USER, HEADINGS, LOGIN_FAILED, SECRET, USER


def test_tc101_login_success(signed_in, form):
    assert form.shows_heading(HEADINGS["booking"])


@pytest.mark.parametrize(
    "user, secret",
    [(BAD_USER, BAD_SECRET), (USER, BAD_SECRET)],
    ids=["tc102-both-wrong", "tc103-wrong-password"],
)
def test_login_rejected(portal, user, secret):
    portal.start_booking()
    portal.sign_in(user, secret)
    assert portal.alert_text() == LOGIN_FAILED


def test_tc104_booking_needs_login(portal):
    portal.start_booking()
    assert portal.shows_heading(HEADINGS["login"])


def test_tc105_logout(signed_in):
    signed_in.menu("Logout")
    assert signed_in.shows_heading(HEADINGS["home"])


def test_tc115_history(signed_in):
    signed_in.menu("History")
    assert signed_in.shows_heading(HEADINGS["history"])
