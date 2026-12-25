"""Appointment form aur confirmation."""
import pytest

from settings import BRANCHES, HEADINGS, PLANS, future_date


def test_tc106_branch_list(signed_in, form):
    assert form.branch_names() == BRANCHES


@pytest.mark.parametrize("branch", BRANCHES)
def test_tc107_branch_on_receipt(book, receipt, branch):
    book(branch=branch)
    assert receipt.value("branch") == branch


@pytest.mark.parametrize("plan", PLANS)
def test_tc108_plan_on_receipt(book, receipt, plan):
    book(plan=plan, note=None)
    assert receipt.value("plan") == plan


@pytest.mark.parametrize("repeat, shown", [(True, "Yes"), (False, "No")])
def test_tc109_readmission(book, receipt, repeat, shown):
    book(repeat=repeat, note=None)
    assert receipt.value("repeat") == shown


@pytest.mark.parametrize(
    "field, key",
    [("date", "visit_date"), ("note", "note")],
    ids=["tc110-date", "tc111-note"],
)
def test_single_detail(book, receipt, field, key):
    sent = book()
    assert receipt.value(field) == sent[key]


def test_tc112_full_receipt(book, receipt):
    sent = book()
    assert receipt.snapshot() == {
        "branch": sent["branch"],
        "repeat": "Yes",
        "plan": sent["plan"],
        "date": sent["visit_date"],
        "note": sent["note"],
    }


def test_tc113_date_is_required(book, form):
    book(visit_date=None, note=None, repeat=False)
    assert form.shows_heading(HEADINGS["booking"])


def test_tc114_return_home(book, receipt):
    book()
    receipt.back_home()
    assert receipt.shows_heading(HEADINGS["home"])
    assert receipt.browser.title == HEADINGS["home"]


def test_tc116_headings_along_the_way(portal, form, receipt):
    assert portal.shows_heading(HEADINGS["home"])
    portal.start_booking()
    assert portal.shows_heading(HEADINGS["login"])
    portal.sign_in()
    assert form.shows_heading(HEADINGS["booking"])
    form.submit(branch=BRANCHES[-1], plan="Medicaid", visit_date=future_date())
    assert receipt.shows_heading(HEADINGS["receipt"])
