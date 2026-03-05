from utils.wait_utils import WaitUtils
from utils.logger import get_logger


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait_utils = WaitUtils(driver)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url):
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def get_title(self):
        title = self.driver.title
        self.logger.info(f"Page title: {title}")
        return title