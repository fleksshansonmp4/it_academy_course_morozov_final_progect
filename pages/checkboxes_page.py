from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class CheckBoxPage(BasePage):
    URL = "https://www.qa-practice.com/elements/checkbox/single_checkbox"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу Checkboxes")
        self.checkbox = page.locator("#id_checkbox_0")
        self.checkbox_label = page.locator(f"label[for='id_checkbox_0']")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def switch_state_to_checked_checkbox(self):
        self.checkbox.check()
        logger.info("Переключаем checkbox в состояние checked")

    def check_checked_state_checkbox(self):
        expect(self.checkbox).to_be_checked()
        logger.info("Проверяем что checkbox в состоянии checked")

    def switch_state_to_uncheck_checkbox(self):
        self.checkbox.uncheck()
        logger.info("Переключаем checkbox в состояние unchecked")

    def check_unchecked_state_checkbox(self):
        expect(self.checkbox).not_to_be_checked()
        logger.info("Проверяем что checkbox в состоянии unchecked")

    def click_submit_button(self):
        self.submit_button.click()
        logger.info("Нажимаем кнопку Submit")

    def check_one_checkbox_on_page(self):
        expect(self.checkbox).to_have_count(1)
        logger.info("Проверяем что чек-бокс один")

    def check_checkbox_label(self):
        expect(self.checkbox_label).to_contain_text("Select me or not")
        logger.info("Проверяем что подпись соответствует 'Select me or not'")

    def check_enable_submit_button(self):
        expect(self.submit_button).to_be_enabled()
        logger.info("Проверяет что Submit активна")

    def check_visible_result_text(self):
        expect(self.result_text).to_be_visible()
        logger.info("Проверяем что видно результат на дисплее после нажатия Submit")

    def check_not_visible_result_text(self):
        expect(self.result_text).not_to_be_visible()
        logger.info("Проверяем что не видно результат на дисплее после нажатия Submit")
