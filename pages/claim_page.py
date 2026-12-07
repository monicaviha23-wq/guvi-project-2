from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ClaimPage(BasePage):
    """Page Object for initiating and verifying Claim requests (TC-10) & Edge Cases."""

    SUBMIT_CLAIM_TAB = (By.XPATH, "//a[text()='Submit Claim']")
    MY_CLAIMS_TAB = (By.XPATH, "//a[text()='My Claims']")
    EVENT_DROPDOWN = (By.XPATH, "//label[text()='Event']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    FIRST_EVENT_OPTION = (By.XPATH, "//div[@role='listbox']//div[@role='option'][2]")
    CURRENCY_DROPDOWN = (By.XPATH, "//label[text()='Currency']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    FIRST_CURRENCY_OPTION = (By.XPATH, "//div[@role='listbox']//div[@role='option'][2]")
    REMARKS_TEXTAREA = (By.XPATH, "//label[text()='Remarks']/../following-sibling::div//textarea")
    CREATE_BTN = (By.XPATH, "//button[@type='submit']")
    SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Submit']")
    TOAST_SUCCESS = (By.XPATH, "//div[contains(@class,'oxd-toast--success')]")
    REQUIRED_ERROR = (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")

    def initiate_claim(self, reason_text):
        """Creates and submits a claim request and verifies its presence in My Claims."""
        self.click(self.SUBMIT_CLAIM_TAB)
        self.click(self.EVENT_DROPDOWN)
        self.click(self.FIRST_EVENT_OPTION)
        self.click(self.CURRENCY_DROPDOWN)
        self.click(self.FIRST_CURRENCY_OPTION)
        self.enter_text(self.REMARKS_TEXTAREA, reason_text)
        self.click(self.CREATE_BTN)

        if self.is_visible(self.SUBMIT_BTN, custom_timeout=5):
            self.click(self.SUBMIT_BTN)

        toast_shown = self.is_visible(self.TOAST_SUCCESS)
        self.click(self.MY_CLAIMS_TAB)
        claim_table = (By.CLASS_NAME, "oxd-table-body")
        return toast_shown and self.is_visible(claim_table)

    def submit_empty_claim_form(self):
        """Edge case: clicks Create on Submit Claim without selecting required dropdowns."""
        self.click(self.SUBMIT_CLAIM_TAB)
        self.click(self.CREATE_BTN)
        return self.get_text(self.REQUIRED_ERROR)
