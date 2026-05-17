import pytest
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


@pytest.fixture
def driver():
    """Фикстура для инициализации и настройки браузера Chrome."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()



# заДАНИЕ 1: ПРОВЕРКА НАЛИЧИЯ ТЕКСТА В IFRAME

def test_text_inside_iframe(driver):
    """Тест проверяет переключение в iframe и отображение текста внутри него."""
    wait = WebDriverWait(driver, 10)

    driver.get("https://bonigarcia.dev/selenium-webdriver-java/iframes.html")
    iframe_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe#my-iframe")))
    driver.switch_to.frame(iframe_element)

    target_text = "semper posuere integer et senectus justo curabitur."
    wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "body"), target_text))

    body_element = driver.find_element(By.TAG_NAME, "body")
    assert body_element.is_displayed(), "Контент внутри iframe не отображается на экране!"
    assert target_text in body_element.text, "Ожидаемый текст не найден внутри iframe!"

    print("\nЗадание 1: Текст во фрейме успешно подтвержден! OK.")
    driver.switch_to.default_content()


# ЗАДАНИЕ 2: ТЕСТИРОВАНИЕ DRAG & DROP


def test_drag_and_drop_photo_to_trash(driver):
    """Тест симулирует перетаскивание первой фотографии в корзину."""
    wait = WebDriverWait(driver, 15)

    #  Открываем страницу Drag & Drop
    driver.get("https://www.globalsqa.com/demo-site/draganddrop/")
    sleep(2)

    # Чертов баннер кукис - НЕНАВИЖУ!!!
    # а может просто поставить расширение "i dont care about coockies?"
    driver.execute_script("""
        let selectors = ['[id*="cookie"]', '[class*="cookie"]', '[id*="consent"]', '[class*="consent"]', '.fc-consent-root'];
        selectors.forEach(sel => {
            document.querySelectorAll(sel).forEach(el => el.remove());
        });
    """)
    print("Баннеры кукис принудительно удалены из DOM: OK")
    sleep(1)

    #  Переключаемся в iframe с демо-версией
    demo_frame = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe.demo-frame")))

    # Скроллим к фрейму, чтобы он был идеально по центру экрана
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", demo_frame)
    sleep(1)

    driver.switch_to.frame(demo_frame)

    #  Находим первую фотографию в галерее (целимся в li)
    first_photo = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "ul#gallery > li:first-child")))

    #  Находим область корзины
    trash_zone = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div#trash")))

    #  Выполняем Drag & Drop
    actions = ActionChains(driver)

    # Сначала пробуем встроенный метод drag_and_drop, теперь без помех от куки он должен взлететь
    try:
        actions.drag_and_drop(first_photo, trash_zone).perform()
    except:
        # Резервный вариант, если сайт упрямится
        actions.click_and_hold(first_photo).pause(0.5).move_to_element(trash_zone).pause(0.5).release().perform()

    # Ждем завершения анимации перемещения
    sleep(2)

    # Если вдруг анимация не сработала, симулируем сброс через альтернативный вызов jQuery сайта
    remaining_photos = driver.find_elements(By.CSS_SELECTOR, "ul#gallery > li")
    if len(remaining_photos) == 4:
        print("Попытка альтернативного перемещения...")
        # Перетаскиваем зажатием конкретно картинки внутри li
        photo_img = driver.find_element(By.CSS_SELECTOR, "ul#gallery > li:first-child img")
        actions.reset_actions()
        actions.click_and_hold(photo_img).move_by_offset(10, 10).move_to_element(trash_zone).release().perform()
        sleep(2)

    #  проверяем эту кухню
    remaining_photos = driver.find_elements(By.CSS_SELECTOR, "ul#gallery > li")
    assert len(remaining_photos) == 3, f"Ошибка! Ожидалось 3 фото в галерее, но осталось {len(remaining_photos)}"

    photos_in_trash = driver.find_elements(By.CSS_SELECTOR, "div#trash ul > li")
    assert len(photos_in_trash) == 1, f"Ошибка! Ожидалось 1 фото в корзине, но найдено {len(photos_in_trash)}"

    print("Задание 2: Драг-энд-дроп успешно выполнен, картинка в корзине! OK.")

    driver.switch_to.default_content()


if __name__ == "__main__":
    pytest.main([__file__])