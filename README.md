# Automated Testing of HR Management Web Application (OrangeHRM)

## Overview
Automated end-to-end test suite for `https://opensource-demo.orangehrmlive.com` built with **Python, Selenium WebDriver, and Pytest** using the **Page Object Model (POM)** pattern.

## Features
- **Page Object Model (`pages/`)**: Separates UI locators and actions from test cases.
- **Explicit Waits & Exception Handling (`pages/base_page.py`)**: Uses `WebDriverWait` and `expected_conditions` instead of hardcoded sleeps.
- **Data-Driven Testing (`data/login_data.csv`)**: Validates login across valid and invalid credential sets.
- **Cross-Browser Support (`tests/conftest.py`)**: Supports Chrome, Edge, and Firefox via `--browser`, cleans up the browser with `driver.quit()`, and embeds failure screenshots in the HTML report.
- **Reporting & Logging**: Outputs `reports/OrangeHRM_Test_Report.html` and `logs/test_execution.log`.

## Test Coverage
- **TC-01 to TC-10**: Data-driven login + logout, home URL check, login field checks, main menu check, create user + login, search created user, forgot password, My Info sub-menus, assign leave + leave records, and submit claim request.
- **TC-11 to TC-15**: Blank login fields, non-existent user search, password mismatch, invalid leave date range, and empty claim form submission.

## Run Commands
```bash
pip install -r requirements.txt
python -m pytest
python -m pytest --browser=edge
