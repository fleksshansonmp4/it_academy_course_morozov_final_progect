from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class TextAreaPage(BasePage):
    URL = "https://www.qa-practice.com/elements/textarea/single"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу TextArea")
        self.textarea_label = page.locator(f"label[for='id_text_area']")
        self.textarea = page.locator(f"#id_text_area")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def fill_textarea(self, text):
        self.textarea.fill(text)
        logger.info("Заполняем textarea")

    def click_submit(self):
        self.submit_button.click()
        logger.info("Нажимает кнопку submit")

    def check_textarea_label(self):
        expect(self.textarea_label).to_have_text("Text area*")
        logger.info("Проверяем что название label соответствует требованию")

    def check_textarea_required(self):
        expect(self.textarea).to_have_attribute("required")
        logger.info("Проверяем атрибут required а textarea")

    def check_visible_text_result(self):
        expect(self.result_text).to_be_visible()
        logger.info("Проверяем видимость text result")

    def check_not_visible_text_result(self):
        expect(self.result_text).not_to_be_visible()
        logger.info("Проверяем НЕвидимость text result")

    def check_text_in_result(self, text):
        expect(self.result_text).to_have_text(text)
        logger.info("Проверяем текст в text result")

    def check_text_in_textarea_after_fill(self, text):
        expect(self.textarea).to_have_value(text)
        logger.info("Проверяем что текст вводится в textarea")