
from pages.base_page import BasePage


class HistoryPage(BasePage):

    def is_history_page_opened(self):
        return self.get_title() == "History"
