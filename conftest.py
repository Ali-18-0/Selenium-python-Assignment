
import pytest
import json

from pathlib import Path
from selenium import webdriver


@pytest.fixture
def test_data():
    data_path = Path(__file__).parent / "data" / "Data.json"

    with open(data_path, "r", encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture
def driver(test_data):
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(options=options)
    browser.maximize_window()
    browser.get(test_data["url"])

    yield browser

    browser.quit()
