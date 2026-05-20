import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.iframe_page import IframePage
from pages.drag_drop_page import DragDropPage


@pytest.fixture
def driver():
    """Фикстура инициализации Chrome с отключением менеджеров паролей и всплывающих окон."""
    options = Options()

    #  выключаем менеджер паролей и всякий мусор в хроме! FINISH HIM!
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=SafeBrowsing,PasswordLeakDetection,AutofillPasswordCheck")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()



# Тестирование iframe (Bonigarcia)


def test_iframe_text_display(driver):
    # Выносим все параметры и ожидаемые данные в переменные
    target_url = "https://bonigarcia.dev/selenium-webdriver-java/iframes.html"
    expected_text = "semper posuere integer et senectus justo curabitur."

    iframe_page = IframePage(driver)

    # Открыть страницу
    iframe_page.open_url(target_url)

    # Переключиться в iframe
    iframe_page.switch_into_target_iframe()

    # Найти элемент и получить его текст
    actual_text = iframe_page.get_iframe_text()

    # Проверить, что искомый текст отображается (содержится в элементе)
    assert expected_text in actual_text, (
        f"Ожидаемый текст '{expected_text}' не найден во фрейме. "
        f"Фактический текст: '{actual_text}'"
    )



# ЗАдание 2: Тестирование Drag & Drop


def test_drag_and_drop_photo_to_trash(driver):
    # Выносим всё в переменные
    target_url = "https://www.globalsqa.com/demo-site/draganddrop/"
    expected_remaining_photos = 3
    expected_trash_photos = 1

    drag_drop_page = DragDropPage(driver)

    #  Открыть страницу Drag & Drop
    drag_drop_page.open_url(target_url)

    # Переключиться во фрейм демо-стенда
    drag_drop_page.switch_to_demo_frame()

    # Go to Trash!
    drag_drop_page.drag_first_photo_to_trash()

    # да да да
    drag_drop_page.wait_for_gallery_count(expected_remaining_photos)

    # проверО4ка
    actual_remaining = drag_drop_page.get_main_gallery_count()
    actual_in_trash = drag_drop_page.get_trash_gallery_count()

    # Ассерты
    assert actual_remaining == expected_remaining_photos, (
        f"Фигушки! В основной галерее должно остаться {expected_remaining_photos} фото, "
        f"но там {actual_remaining}."
    )
    assert actual_in_trash == expected_trash_photos, (
        f"А вот и нет! В корзине должно быть {expected_trash_photos} фото, "
        f"а там обнаружено {actual_in_trash}."
    )