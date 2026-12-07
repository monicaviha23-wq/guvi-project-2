from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for Dashboard, Main Sidebar Menu verification, and Logout."""

    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")
    USER_DROPDOWN = (By.CLASS_NAME, "oxd-userdropdown-tab")
    LOGOUT_LINK = (By.XPATH, "//a[text()='Logout']")

    MAIN_MENU_ITEMS = [
        "Admin",
        "PIM",
        "Leave",
        "Time",
        "Recruitment",
        "My Info",
        "Performance",
        "Dashboard",
    ]

    def is_dashboard_displayed(self):
        return self.is_visible(self.DASHBOARD_HEADER)

    def verify_main_menu_items(self):
        """Verifies visibility and enabled status of all required main menu items."""
        missing_or_disabled = []
        for item in self.MAIN_MENU_ITEMS:
            locator = (By.XPATH, "//span[contains(@class,'oxd-main-menu-item--name') and text()='" + item + "']")
            if not (self.is_visible(locator) and self.is_enabled(locator)):
                missing_or_disabled.append(item)
        return missing_or_disabled

    def navigate_to_menu(self, menu_name):
        """Clicks a module in the main sidebar."""
        locator = (By.XPATH, "//span[contains(@class,'oxd-main-menu-item--name') and text()='" + menu_name + "']")
        self.click(locator)

    def logout(self):
        """Logs out of the active session."""
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT_LINK)