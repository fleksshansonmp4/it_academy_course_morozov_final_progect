import pytest
import re
from playwright.sync_api import Page
from pathlib import Path
from datetime import datetime

from pages.input_page import InputPage
from pages.button_page import ButtonPage
from pages.checkboxes_page import CheckBoxPage
from pages.select_page import SelectPage
from pages.textarea_page import TextAreaPage
from pages.drag_and_drop_page import DragAndDropPage
from pages.practice_form_page import PracticeFormPage

@pytest.fixture()
def input_page(page: Page):
    return InputPage(page)

@pytest.fixture()
def button_page(page: Page):
    return ButtonPage(page)

@pytest.fixture()
def checkbox_page(page: Page):
    return CheckBoxPage(page)

@pytest.fixture()
def select_page(page: Page):
    return SelectPage(page)

@pytest.fixture()
def textarea_page(page: Page):
    return TextAreaPage(page)

@pytest.fixture()
def drag_and_drop_page(page: Page):
    return DragAndDropPage(page)

@pytest.fixture()
def practice_form_page(page: Page):
    return PracticeFormPage(page)

SCREENSHOTS_DIR = Path("reports/screenshots_history")

@pytest.fixture(autouse=True)
def take_screenshot_after_test(request: pytest.FixtureRequest, page: Page):
    # Сначала выполняется сам тест
    yield

    # Код ниже сработает сразу после завершения теста (и при успехе, и при падении)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    # Генерируем уникальное имя: Дата_Время_НазваниеТеста.png
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # Очищаем имя теста от спецсимволов (актуально для параметризованных тестов)
    safe_test_name = re.sub(r"[^\w\-_.]", "_", request.node.name)

    file_path = SCREENSHOTS_DIR / f"{timestamp}_{safe_test_name}.png"
    page.screenshot(path=file_path, full_page=True)