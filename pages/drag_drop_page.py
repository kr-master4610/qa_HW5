from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage


class DragDropPage(BasePage):
    # Локаторы для баннера куки (находятся на основном контенте)
    COOKIE_AGREE_BUTTON = (By.XPATH, "//button[contains(., 'Соглашаюсь') or contains(., 'Agree')]")

    DEMO_IFRAME = (By.CSS_SELECTOR, "iframe.demo-frame")
    GALLERY_ITEMS = (By.CSS_SELECTOR, "ul#gallery > li")
    FIRST_PHOTO = (By.CSS_SELECTOR, "ul#gallery > li:first-child img")
    TRASH_ZONE = (By.CSS_SELECTOR, "div#trash")
    TRASH_ITEMS = (By.CSS_SELECTOR, "div#trash ul > li")

    def switch_to_demo_frame(self):
        """Закрывает баннер куки (если есть), скроллит к фрейму и переключает контекст."""
        # Шаг А: Обработка баннера куки (GDPR) до переключения во фрейм
        try:
            # Уменьшаем таймаут, чтобы не ждать долго, если баннера нет
            self.driver.implicitly_wait(2)
            agree_buttons = self.driver.find_elements(*self.COOKIE_AGREE_BUTTON)
            if agree_buttons and agree_buttons[0].is_displayed():
                agree_buttons[0].click()
        except:
            pass  # Если баннер не появился, просто идем дальше
        finally:
            self.driver.implicitly_wait(0)

        # Шаг Б: Работа с фреймом демо-стенда
        iframe_element = self.wait_for_element_visible(self.DEMO_IFRAME)

        # Удаляем рекламу, которая может сдвигать интерфейс
        self.driver.execute_script("""
            var elements = document.querySelectorAll('iframe[id*="google"], div[class*="ad"]');
            for (var i = 0; i < elements.length; i++) { elements[i].remove(); }
        """)

        # Центрируем фрейм на экране
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", iframe_element)

        # Переключаемся внутрь фрейма
        self.switch_to_frame_by_locator(self.DEMO_IFRAME)

    def drag_first_photo_to_trash(self):
        """Захватывает первую фотографию и перетаскивает её в корзину."""
        source_element = self.wait_for_element_visible(self.FIRST_PHOTO)
        target_element = self.wait_for_element_visible(self.TRASH_ZONE)

        actions = ActionChains(self.driver)
        actions.drag_and_drop(source_element, target_element).perform()

    def wait_for_gallery_count(self, expected_count):
        """Динамически ожидает, пока количество фото в галерее станет равным expected_count."""
        self.wait.until(lambda d: len(d.find_elements(*self.GALLERY_ITEMS)) == expected_count)

    def get_main_gallery_count(self):
        """Возвращает текущее количество фотографий в основной галерее."""
        return len(self.driver.find_elements(*self.GALLERY_ITEMS))

    def get_trash_gallery_count(self):
        """Возвращает текущее количество фотографий внутри корзины."""
        return len(self.driver.find_elements(*self.TRASH_ITEMS))