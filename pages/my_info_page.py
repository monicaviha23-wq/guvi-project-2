from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MyInfoPage(BasePage):
    """Page Object for My Info sub-menu validation (TC-08)."""

    SUB_MENUS = [
        "Personal Details",
        "Contact Details",
        "Emergency Contacts",
        "Dependents",
        "Immigration",
        "Job",
        "Salary",
        "Report-to",
        "Qualifications",
        "Memberships",
    ]

    def verify_sub_menus(self):
        """Clicks each expected My Info tab and verifies it opens properly."""
        failed_tabs = []
        for tab in self.SUB_MENUS:
            tab_locator = (By.XPATH, "//a[contains(@class,'orangehrm-tabs-item') and text()='" + tab + "']")
            if self.is_visible(tab_locator):
                self.click(tab_locator)
            else:
                failed_tabs.append(tab)
        return failed_tabs