from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class SelectPage(BasePage):
    URL = "https://www.qa-practice.com/elements/select/single_select"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу Select")
        self.select = page.locator("#id_choose_language")
        self.label_select = page.locator("label[for='id_choose_language']")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def choose_in_select(self, value):
        self.select.select_option(value)
        logger.info(f"Выбрали {value} в выпадающем списке")

    def click_submit_button(self):
        self.submit_button.click()
        logger.info("Нажали кнопку Submit")

    def check_select_label(self):
        expect(self.label_select).to_have_text("Choose language*")
        logger.info("Проверяем название выпадающего списка")

    def check_required_select(self):
        expect(self.select).to_have_attribute("required")
        logger.info("Проверяем что select присвоено свойство required")

    def check_print_value_in_select(self, value):
        self.choose_in_select(value)
        expect(self.select).to_contain_text(value)
        logger.info("Проверяем что в select выводится название выбранного value")

    def check_visible_result_text(self):
        expect(self.result_text).to_be_visible()
        logger.info("Проверяем что видно результат на дисплее после нажатия Submit")

    def check_not_visible_result_text(self):
        expect(self.result_text).not_to_be_visible()
        logger.info("Проверяем что не видно результат на дисплее после нажатия Submit")

    def check_select_and_result_text(self, text):
        expect(self.result_text).to_have_text(text)
        logger.info("Проверяем что текст в select соответствует result-text")