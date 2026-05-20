from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        """Открывает указанный URL."""
        self.driver.get(url)

    def wait_for_element_visible(self, locator):
        """Ожидает видимости элемента на странице."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_all_elements_visible(self, locator):
        """Ожидает видимости всех элементов, подходящих под локатор."""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def switch_to_frame_by_locator(self, locator):
        """Ожидает появления фрейма и переключается в него."""
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))

    def switch_to_default_content(self):
        """Возвращается из фрейма на основную страницу."""
        self.driver.switch_to.default_content()