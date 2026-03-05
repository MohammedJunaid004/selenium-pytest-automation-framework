import pytest
from utils.driver_factory import get_driver
from utils.screenshot_utils import take_screenshot


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests"
    )


@pytest.fixture
def driver(request):

    browser = request.config.getoption("--browser")

    driver = get_driver(browser)

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            take_screenshot(driver, item.name)

def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project Name"] = "Mini Automation Framework"
        config._metadata["Tester"] = "Mohammed Junaid"