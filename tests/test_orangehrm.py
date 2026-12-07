import csv
import time
import logging
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import AdminPage
from pages.my_info_page import MyInfoPage
from pages.leave_page import LeavePage
from pages.claim_page import ClaimPage

logger = logging.getLogger(__name__)


def load_login_data(filepath="data/login_data.csv"):
    """Loads test credential rows from external CSV file."""
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


class TestOrangeHRM:
    """Complete Positive, Negative, and Edge Case Automation Suite for OrangeHRM."""

    created_username = "AutoUser_" + str(int(time.time()))
    created_password = "Password@123"

    @pytest.mark.parametrize("row", load_login_data())
    def test_case_01_data_driven_login(self, driver, row):
        """TC-01: Validate login functionality using valid & invalid CSV datasets + logout."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)

        login_page.load()
        username = row["Username"]
        password = row["Password"]
        expected = row["Expected Status"]

        logger.info("Executing " + row["Test ID"] + " | Username: " + username)
        login_page.login(username, password)

        if expected == "Valid":
            assert dashboard.is_dashboard_displayed(), "Valid login failed to load Dashboard."
            dashboard.logout()
            assert login_page.are_login_fields_ready(), "User was not redirected to login page after logout."
        else:
            error_msg = login_page.get_invalid_login_message()
            assert "Invalid credentials" in error_msg, "Expected 'Invalid credentials', got: " + error_msg

    def test_case_02_home_url_accessible(self, driver):
        """TC-02: Verify that the home URL is accessible and loads without error."""
        login_page = LoginPage(driver)
        login_page.load()
        assert "orangehrmlive" in driver.current_url.lower(), "Unexpected URL: " + driver.current_url
        assert "OrangeHRM" in driver.title, "Unexpected page title: " + driver.title

    def test_case_03_login_fields_visibility(self, driver):
        """TC-03: Validate visibility and enabled state of username and password fields."""
        login_page = LoginPage(driver)
        login_page.load()
        assert login_page.are_login_fields_ready(), "Username and password fields must be visible and enabled."

    def test_case_04_main_menu_items(self, driver):
        """TC-04: Verify visibility and clickability of all main menu items after login."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        missing = dashboard.verify_main_menu_items()
        assert len(missing) == 0, "Missing or disabled menu items: " + str(missing)

    def test_case_05_create_new_user_and_login(self, driver):
        """TC-05: Create a new user in Admin and validate login with new credentials."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        admin_page = AdminPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Admin")

        created = admin_page.create_new_user("a", self.created_username, self.created_password)
        assert created, "Failed to save new user in Admin module."

        dashboard.logout()
        login_page.login(self.created_username, self.created_password)
        assert dashboard.is_dashboard_displayed(), "Newly created user failed to log in."

    def test_case_06_validate_new_user_in_admin_list(self, driver):
        """TC-06: Validate presence of the newly created user in Admin > User Management."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        admin_page = AdminPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Admin")

        found = admin_page.search_user_in_list(self.created_username)
        assert found, "Created user " + self.created_username + " was not found in Admin user list."

    def test_case_07_forgot_password_link(self, driver):
        """TC-07: Verify Forgot Password link functionality and confirmation message."""
        login_page = LoginPage(driver)
        login_page.load()

        confirmation_header = login_page.trigger_forgot_password("Admin")
        assert "Reset Password link sent successfully" in confirmation_header, (
            "Unexpected Forgot Password message: " + confirmation_header
        )

    def test_case_08_my_info_sub_menus(self, driver):
        """TC-08: Validate presence and clickability of sub-menu items under My Info."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        my_info = MyInfoPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("My Info")

        failed_tabs = my_info.verify_sub_menus()
        assert len(failed_tabs) == 0, "Missing or unclickable My Info tabs: " + str(failed_tabs)

    def test_case_09_assign_leave_and_verify_records(self, driver):
        """TC-09: Assign leave to an employee and verify leave records."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        leave_page = LeavePage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Leave")

        assigned = leave_page.assign_leave("a", "2026-12-10", "2026-12-10")
        assert assigned, "Leave assignment did not display success confirmation."

        record_visible = leave_page.verify_leave_in_records("2026-12-01", "2026-12-31")
        assert record_visible, "Assigned leave records table did not load."

    def test_case_10_initiate_claim_request(self, driver):
        """TC-10: Initiate a claim request and verify submission in claim history."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        claim_page = ClaimPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Claim")

        submitted = claim_page.initiate_claim("Client visit travel reimbursement")
        assert submitted, "Claim request submission failed or claim history did not load."

    def test_edge_11_blank_login_fields(self, driver):
        """Edge Case: Submitting blank username and password displays 'Required' validation."""
        login_page = LoginPage(driver)
        login_page.load()
        login_page.click_login_without_credentials()

        errors = login_page.get_required_field_errors()
        assert len(errors) >= 2, "Expected 'Required' validation for both fields."
        assert all("Required" in err for err in errors), "Unexpected error text: " + str(errors)

    def test_negative_12_search_nonexistent_user(self, driver):
        """Negative Case: Searching for a non-existent username displays 'No Records Found'."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        admin_page = AdminPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Admin")

        assert admin_page.is_no_records_found_displayed("InvalidUser_99999"), (
            "Expected 'No Records Found' for non-existent user."
        )

    def test_edge_13_add_user_password_mismatch(self, driver):
        """Edge Case: Mismatched password and confirm password triggers 'Passwords do not match'."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        admin_page = AdminPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Admin")

        error_text = admin_page.trigger_password_mismatch_error("Password@123", "Different@123")
        assert "Passwords do not match" in error_text, "Expected mismatch error, got: " + error_text

    def test_edge_14_submit_empty_claim_form(self, driver):
        """Edge Case: Submitting Claim form without required Event/Currency shows 'Required' error."""
        login_page = LoginPage(driver)
        dashboard = DashboardPage(driver)
        claim_page = ClaimPage(driver)

        login_page.load()
        login_page.login("Admin", "admin123")
        dashboard.navigate_to_menu("Claim")

        error_text = claim_page.submit_empty_claim_form()
        assert "Required" in error_text, "Expected 'Required' validation on empty claim form, got: " + error_text



