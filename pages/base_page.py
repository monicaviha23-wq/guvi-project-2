import logging
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
)

logger = logging.getLogger(__name__)


class BasePage:
    """Base Page encapsulating explicit waits, autocomplete handling, and exception resilience."""

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        """Navigates to the specified URL."""
        try:
            logger.info("Navigating to URL: " + url)
            self.driver.get(url)
        except Exception as e:
            logger.error("Failed to open URL " + url + ": " + str(e))
            raise

    def find_element(self, locator):
        """Waits until element is visible and returns it."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            logger.error("Element not visible within timeout: " + str(locator))
            raise

    def click(self, locator):
        """Waits until element is clickable and clicks it."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except (TimeoutException, ElementClickInterceptedException) as e:
            logger.error("Unable to click element " + str(locator) + ": " + str(e))
            raise

    def enter_text(self, locator, text):
        """Clears an input field and types the given text."""
        try:
            element = self.find_element(locator)
            element.click()
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.BACKSPACE)
            element.send_keys(text)
        except Exception as e:
            logger.error("Failed to enter text into " + str(locator) + ": " + str(e))
            raise

    def select_from_autocomplete(self, input_locator, option_locator, hint_text):
        """Types a search hint into an autocomplete field and clicks the loaded option."""
        try:
            self.enter_text(input_locator, hint_text)
            option = self.wait.until(EC.element_to_be_clickable(option_locator))
            option.click()
        except TimeoutException:
            logger.error("Autocomplete option did not load for hint: " + hint_text)
            raise

    def is_visible(self, locator, custom_timeout=None):
        """Returns True if element becomes visible within timeout, else False."""
        try:
            wait_obj = WebDriverWait(self.driver, custom_timeout) if custom_timeout else self.wait
            return wait_obj.until(EC.visibility_of_element_located(locator)).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def is_enabled(self, locator):
        """Returns True if element is enabled for user interaction, else False."""
        try:
            return self.find_element(locator).is_enabled()
        except (TimeoutException, NoSuchElementException):
            return False

    def get_text(self, locator):
        """Returns visible text of an element."""
        try:
            return self.find_element(locator).text
        except Exception as e:
            logger.error("Failed to get text from " + str(locator) + ": " + str(e))
            return ""