# Clinic Booking UI Tests

CURA demo site ke automated tests (Python, Selenium, pytest).

## Run kaise karein (VS Code terminal)

    python -m venv venv
    venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    pytest

Google Chrome installed hona chahiye aur internet on ho.

Allure report (optional, Allure CLI chahiye):

    pytest --alluredir=allure-results
    allure serve allure-results

## Structure

- `settings.py`: URL, test data, expected values
- `ui/`: page objects
- `checks/`: test cases (TC-101 se TC-116)
- `conftest.py`: browser aur shared fixtures
