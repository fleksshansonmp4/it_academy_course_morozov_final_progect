from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class ButtonPage(BasePage):
    URL = "https://www.qa-practice.com/elements/button/disabled"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу Button")
        self.select_state = page.locator("#id_select_state")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def select_state_change_enable(self):
        self.select_state.select_option("Enabled")
        logger.info(f"Выбрали Enabled в выпадающем списке")

    def check_submit_button_enabled(self):
        expect(self.submit_button).not_to_be_disabled()
        logger.info("Проверяем что кнопка Submit активна")

    def select_state_change_disable(self):
        self.select_state.select_option("Disabled")
        logger.info(f"Выбрали Disabled в выпадающем списке")

    def check_submit_button_disabled(self):
        expect(self.submit_button).to_be_disabled()
        logger.info("Проверяем что кнопка Submit отключена")

    def click_button_submit(self):
        self.submit_button.click()
        logger.info("Нажали кнопку Submit")

    def check_visible_result_text(self):
        expect(self.result_text).to_be_visible()
        logger.info("Проверяем что появился текст после нажатия Submit")

    def check_not_visible_result_text(self):
        expect(self.result_text).not_to_be_visible()
        logger.info("Проверяем что НЕ появился текст после нажатия Submit")