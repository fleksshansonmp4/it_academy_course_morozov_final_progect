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
        self.label_select = page.get_by_text("Choose language*")
        self.submit_button = page.locator("#submit-id-submit")
        self.result_text = page.locator("#result-text")

    def choose_in_select(self, value):
        self.select.select_option(value)
        logger.info(f"Выбрали {value} в выпадающем списке")

    def click_submit_button(self):
        self.submit_button.click()
        logger.info("Нажали кнопку Submit")