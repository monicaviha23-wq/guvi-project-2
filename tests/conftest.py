import os
import pytest
import logging
from selenium import webdriver

logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome, edge, or firefox")


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser").lower()
    logger.info("Initializing browser: " + browser)

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        web_driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--start-maximized")
        web_driver = webdriver.Edge(options=options)
    elif browser == "firefox":
        web_driver = webdriver.Firefox()
        web_driver.maximize_window()
    else:
        raise ValueError("Unsupported browser: " + browser)

    yield web_driver

    logger.info("Closing browser session.")
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captures and embeds a screenshot into the HTML report whenever a test fails."""
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver", None)
        if web_driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = "reports/screenshots/" + item.name + ".png"
            web_driver.save_screenshot(screenshot_path)
            logger.error("Test failed. Saved screenshot to: " + screenshot_path)
            if pytest_html:
                extras.append(pytest_html.extras.image("screenshots/" + item.name + ".png"))
    report.extras = extras