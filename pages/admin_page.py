from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):
    """Page Object for Admin > User Management (TC-05, TC-06, & Negative/Edge cases)."""

    ADD_USER_BTN = (By.XPATH, "//button[normalize-space()='Add']")
    USER_ROLE_DROPDOWN = (By.XPATH, "//label[text()='User Role']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    STATUS_DROPDOWN = (By.XPATH, "//label[text()='Status']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    ESS_OPTION = (By.XPATH, "//div[@role='option']//span[text()='ESS']")
    ENABLED_OPTION = (By.XPATH, "//div[@role='option']//span[text()='Enabled']")
    EMPLOYEE_NAME_INPUT = (By.XPATH, "//label[text()='Employee Name']/../following-sibling::div//input")
    VALID_AUTOCOMPLETE_OPTION = (By.XPATH, "//div[@role='listbox']//div[@role='option' and not(contains(.,'Searching'))][1]")
    NEW_USERNAME_INPUT = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")
    NEW_PASSWORD_INPUT = (By.XPATH, "//label[text()='Password']/../following-sibling::div//input")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//label[text()='Confirm Password']/../following-sibling::div//input")
    SAVE_BTN = (By.XPATH, "//button[@type='submit']")
    TOAST_SUCCESS = (By.XPATH, "//div[contains(@class,'oxd-toast--success')]")

    SEARCH_USERNAME_INPUT = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")
    SEARCH_BTN = (By.XPATH, "//button[@type='submit']")
    NO_RECORDS_FOUND = (By.XPATH, "//span[text()='No Records Found']")
    FIELD_ERROR_MSG = (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")

    def create_new_user(self, emp_hint, new_username, new_password):
        """Creates a new ESS user in Admin > User Management."""
        self.click(self.ADD_USER_BTN)
        self.click(self.USER_ROLE_DROPDOWN)
        self.click(self.ESS_OPTION)
        self.select_from_autocomplete(self.EMPLOYEE_NAME_INPUT, self.VALID_AUTOCOMPLETE_OPTION, emp_hint)
        self.click(self.STATUS_DROPDOWN)
        self.click(self.ENABLED_OPTION)
        self.enter_text(self.NEW_USERNAME_INPUT, new_username)
        self.enter_text(self.NEW_PASSWORD_INPUT, new_password)
        self.enter_text(self.CONFIRM_PASSWORD_INPUT, new_password)
        self.click(self.SAVE_BTN)
        return self.is_visible(self.TOAST_SUCCESS)

    def search_user_in_list(self, username):
        """Searches for a username in Admin > User Management and returns True if found."""
        self.enter_text(self.SEARCH_USERNAME_INPUT, username)
        self.click(self.SEARCH_BTN)
        user_cell = (By.XPATH, "//div[@role='row']//div[text()='" + username + "']")
        return self.is_visible(user_cell)

    def is_no_records_found_displayed(self, username):
        """Negative case: searches for non-existent username and verifies 'No Records Found'."""
        self.enter_text(self.SEARCH_USERNAME_INPUT, username)
        self.click(self.SEARCH_BTN)
        return self.is_visible(self.NO_RECORDS_FOUND)

    def trigger_password_mismatch_error(self, password, mismatch_password):
        """Edge case: enters mismatched confirm password and returns validation error text."""
        self.click(self.ADD_USER_BTN)
        self.enter_text(self.NEW_PASSWORD_INPUT, password)
        self.enter_text(self.CONFIRM_PASSWORD_INPUT, mismatch_password)
        return self.get_text(self.FIELD_ERROR_MSG)