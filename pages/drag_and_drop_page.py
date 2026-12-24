from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class DragAndDropPage(BasePage):
    URL = "https://www.qa-practice.com/elements/dragndrop/boxes"

    def __init__(self, page: Page):
        super().__init__(page)
        logger.info("Открываем страницу Drag and Drop")
        self.source = page.locator("#rect-draggable")
        self.target = page.locator("#rect-droppable")
        self.req_header = page.locator("#req_header")

    def drag_in_drop(self):
        self.source.drag_to(self.target)
        logger.info("Переносим drag в drop")

    def drag_not_in_drop(self):
        self.source.drag_to(self.req_header)
        logger.info("Переносим drag НЕ в drop")

    def check_drag_and_drop_on_page(self):
        expect(self.source).to_have_count(1)
        expect(self.target).to_have_count(1)
        logger.info("Проверяем что drag и drop на странице")

    def check_drag_and_drop_names(self):
        expect(self.source).to_have_text("Drag me")
        expect(self.target).to_have_text("Drop here")
        logger.info("Проверяем что drag и drop правильно подписаны")

    def check_drag_in_drop(self):
        expect(self.target).to_contain_text("Dropped!")
        logger.info("Проверяем что drag в drop")

    def check_drag_not_in_drop(self):
        expect(self.source).to_contain_text("Drag me")
        logger.info("Проверяем что drag не в drop")