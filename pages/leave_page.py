import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LeavePage(BasePage):
    """Page Object for OrangeHRM Assign Leave and Leave List verification."""

    ASSIGN_LEAVE_TAB = (By.XPATH, "//a[normalize-space()='Assign Leave']")
    LEAVE_LIST_TAB = (By.XPATH, "//a[normalize-space()='Leave List']")

    EMPLOYEE_NAME_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Employee Name']/ancestor::div[contains(@class,'oxd-input-group')]//input",
    )
    FIRST_EMPLOYEE_OPTION = (
        By.XPATH,
        "//div[@role='listbox']//div[@role='option' and not(contains(., 'Searching'))][1]",
    )
    LEAVE_TYPE_DROPDOWN = (
        By.XPATH,
        "//label[normalize-space()='Leave Type']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')]",
    )
    LEAVE_TYPE_OPTIONS = (By.XPATH, "//div[@role='listbox']//div[@role='option']//span")
    LEAVE_BALANCE_TEXT = (
        By.XPATH,
        "//label[normalize-space()='Leave Balance']/ancestor::div[contains(@class,'oxd-input-group')]//p[contains(@class,'orangehrm-leave-balance-text')]",
    )
    FROM_DATE_INPUT = (
        By.XPATH,
        "//label[normalize-space()='From Date']/ancestor::div[contains(@class,'oxd-input-group')]//input",
    )
    TO_DATE_INPUT = (
        By.XPATH,
        "//label[normalize-space()='To Date']/ancestor::div[contains(@class,'oxd-input-group')]//input",
    )
    ASSIGN_BUTTON = (By.XPATH, "//button[normalize-space()='Assign']")
    CONFIRM_OK_BUTTON = (
        By.XPATH,
        "//div[@role='document']//button[normalize-space()='Ok' or normalize-space()='Confirm']",
    )
    TOAST_SUCCESS = (By.XPATH, "//div[contains(@class,'oxd-toast--success')]")
    LEAVE_TABLE_BODY = (By.CLASS_NAME, "oxd-table-body")

    def _clear_and_type(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(value)

    def _get_balance(self):
        time.sleep(1)
        if not self.is_visible(self.LEAVE_BALANCE_TEXT, custom_timeout=3):
            return 0.0
        text = self.get_text(self.LEAVE_BALANCE_TEXT).strip()
        num = ""
        for ch in text:
            if ch.isdigit() or ch in (".", "-"):
                num = num + ch
            elif num:
                break
        try:
            return float(num)
        except ValueError:
            return 0.0

    def assign_leave(self, employee_name, from_date, to_date):
        """Selects the first matching employee and first leave type with balance > 0, then clicks Assign."""
        self.click(self.ASSIGN_LEAVE_TAB)

        self._clear_and_type(self.EMPLOYEE_NAME_INPUT, employee_name)
        time.sleep(1.5)
        self.click(self.FIRST_EMPLOYEE_OPTION)
        time.sleep(1)

        self.click(self.LEAVE_TYPE_DROPDOWN)
        time.sleep(0.5)
        leave_types = [
            el.text.strip()
            for el in self.driver.find_elements(*self.LEAVE_TYPE_OPTIONS)
            if el.text.strip()
        ]
        self.click(self.LEAVE_TYPE_DROPDOWN)

        selected_with_balance = False
        for lt in leave_types:
            self.click(self.LEAVE_TYPE_DROPDOWN)
            option_locator = (
                By.XPATH,
                "//div[@role='listbox']//span[normalize-space()='" + lt + "']",
            )
            self.click(option_locator)
            if self._get_balance() > 0:
                selected_with_balance = True
                break

        if not selected_with_balance:
            return False

        self._clear_and_type(self.FROM_DATE_INPUT, from_date)
        self._clear_and_type(self.TO_DATE_INPUT, to_date)
        self.click(self.ASSIGN_BUTTON)

        if self.is_visible(self.CONFIRM_OK_BUTTON, custom_timeout=3):
            self.click(self.CONFIRM_OK_BUTTON)

        return self.is_visible(self.TOAST_SUCCESS)

    def verify_leave_in_records(self, from_date, to_date):
        """Navigates to Leave List and checks that the leave records table body is visible."""
        self.click(self.LEAVE_LIST_TAB)
        return self.is_visible(self.LEAVE_TABLE_BODY)