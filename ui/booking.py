"""Appointment form aur confirmation screen."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from ui.screen import Screen


class BookingForm(Screen):
    BRANCH = (By.ID, "combo_facility")
    REPEAT_VISIT = (By.ID, "chk_hospotal_readmission")  # spelling site ki apni hai
    DATE = (By.ID, "txt_visit_date")
    NOTE = (By.ID, "txt_comment")
    SUBMIT = (By.ID, "btn-book-appointment")

    def _dropdown(self):
        return Select(self.wait.until(EC.element_to_be_clickable(self.BRANCH)))

    def branch_names(self):
        return [o.text for o in self._dropdown().options if o.text.strip()]

    def submit(self, branch, plan, repeat=True, visit_date=None, note=None):
        self._dropdown().select_by_visible_text(branch)

        tick = self.wait.until(EC.element_to_be_clickable(self.REPEAT_VISIT))
        if tick.is_selected() != repeat:
            tick.click()

        self.tap((By.ID, f"radio_program_{plan.lower()}"))

        if visit_date:
            self.fill(self.DATE, visit_date)
        if note:
            self.fill(self.NOTE, note)

        self.tap(self.SUBMIT)


class Receipt(Screen):
    FIELDS = {
        "branch": "facility",
        "repeat": "hospital_readmission",
        "plan": "program",
        "date": "visit_date",
        "note": "comment",
    }

    def value(self, field):
        return self.read((By.ID, self.FIELDS[field]))

    def snapshot(self):
        return {field: self.value(field) for field in self.FIELDS}

    def back_home(self):
        self.tap((By.LINK_TEXT, "Go to Homepage"))
