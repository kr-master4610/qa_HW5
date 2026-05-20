from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class IframePage(BasePage):
    IFRAME_ELEMENT = (By.CSS_SELECTOR, "iframe#my-iframe, iframe")
    # Ищем конкретный абзац с нужным текстом внутри iframe
    TEXT_ELEMENT = (By.XPATH, "//p[contains(text(), 'semper posuere')]")

    def switch_into_target_iframe(self):
        """Переключает контекст драйвера внутрь целевого iframe."""
        self.switch_to_frame_by_locator(self.IFRAME_ELEMENT)

    def get_iframe_text(self):
        """Ожидает появление нужного элемента текста и возвращает его."""
        element = self.wait_for_element_visible(self.TEXT_ELEMENT)
        return element.text