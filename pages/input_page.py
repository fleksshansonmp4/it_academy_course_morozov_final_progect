from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class InputPage(BasePage):
    URL = "https://www.qa-practice.com/elements/input/simple"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу Input")
        self.text_string = page.locator("#id_text_string")
        self.result_text = page.locator("#result-text")
        self.error_valid_chars_string = page.get_by_text("Enter a valid string consisting of letters, numbers, underscores or hyphens.")
        self.error_min_chars_string = page.get_by_text("Please enter 2 or more characters")
        self.error_max_chars_string = page.get_by_text("Please enter no more than 25 characters")

    def fill_string(self, text:str):
        self.text_string.fill(text)
        logger.info(f"Вводим текст: {text}")

    def press_enter(self):
        self.text_string.press("Enter")
        logger.info(f"Нажимаем клавишу Enter")

    def check_result_text_not_visible(self):
        expect(self.result_text).not_to_be_visible()
        logger.info(f"Проверяем не появление текст при отправке пустого поля")

    def check_result(self, expected: str):
        expect(self.result_text).to_have_text(expected)
        logger.info(f"Проверяем результат на соответствие с введенным текстом")

    def check_invalid_chars(self):
        expect(self.error_valid_chars_string).to_be_visible()
        logger.info(f"Проверяем Непоявление сообщения при отправке валидных символов")

    def check_min_valid_chars(self):
        expect(self.error_min_chars_string).to_be_visible()
        logger.info(f"Проверяем появление сообщения при отправке менее 2-х символов")

    def check_max_valid_chars(self):
        expect(self.error_max_chars_string).to_be_visible()
        logger.info(f"Проверяем появления сообщения при отправке более 25 символов")