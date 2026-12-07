from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for Login, Blank Input Edge Cases, and Forgot Password workflows."""

    URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    INVALID_ALERT = (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
    REQUIRED_FIELD_ERRORS = (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//p[contains(@class,'orangehrm-login-forgot-header')]")
    RESET_USERNAME_INPUT = (By.NAME, "username")
    RESET_BUTTON = (By.XPATH, "//button[@type='submit']")
    RESET_SUCCESS_HEADER = (By.XPATH, "//h6[contains(@class,'orangehrm-forgot-password-title')]")

    def load(self):
        self.open_url(self.URL)

    def are_login_fields_ready(self):
        """Checks if username and password fields are both visible and enabled."""
        user_ready = self.is_visible(self.USERNAME_INPUT) and self.is_enabled(self.USERNAME_INPUT)
        pass_ready = self.is_visible(self.PASSWORD_INPUT) and self.is_enabled(self.PASSWORD_INPUT)
        return user_ready and pass_ready

    def login(self, username, password):
        """Enters credentials and clicks Login."""
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def click_login_without_credentials(self):
        """Clicks Login button with empty inputs to trigger inline validation."""
        self.click(self.LOGIN_BUTTON)

    def get_invalid_login_message(self):
        """Returns alert text for invalid credentials."""
        return self.get_text(self.INVALID_ALERT)

    def get_required_field_errors(self):
        """Returns list of inline 'Required' messages."""
        elements = self.driver.find_elements(*self.REQUIRED_FIELD_ERRORS)
        return [el.text for el in elements if el.is_displayed()]

    def trigger_forgot_password(self, username):
        """Navigates to Forgot Password, submits username, and returns confirmation header."""
        self.click(self.FORGOT_PASSWORD_LINK)
        self.enter_text(self.RESET_USERNAME_INPUT, username)
        self.click(self.RESET_BUTTON)
        return self.get_text(self.RESET_SUCCESS_HEADER)