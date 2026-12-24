from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class PracticeFormPage(BasePage):
    URL = "https://www.qa-practice.com/forms/practice-form"

    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.gender_radios = page.locator("input[name='gender']")
        self.mobile = page.locator("#userNumber")
        self.date_of_birth = page.locator("#dateOfBirthInput")
        self.subject = page.locator("#subjectsAutocomplete")
        self.hobbies = page.locator("input[name='hobbies']")
        self.pictures = page.locator("#uploadPicture")
        self.current_address = page.locator("#currentAddress")
        self.state = page.locator("#state")
        self.city = page.locator("#city")
        self.submit_button = page.locator("#submit-id-submit")

    def fill_first_name(self, fn):
        self.first_name.fill(fn)

    def fill_last_name(self, ln):
        self.last_name.fill(ln)

    def fill_email(self, email):
        self.email.fill(email)

    def select_gender(self, index):
        self.gender_radios.nth(index).check()

    def fill_mobile(self, number):
        self.mobile.fill(number)

    def fill_calendar(self, date):
        self.date_of_birth.fill(date)

    def fill_subject(self, subject):
        self.subject.fill(subject)
        self.page.keyboard.press("Enter")

    def fill_hobby(self, index):
        self.hobbies.nth(index).check()

    def fill_picture(self, path):
        self.pictures.set_input_files(path)

    def fill_address(self, address):
        self.current_address.fill(address)

    def select_state(self, state):
        dropdown = self.page.locator("#div_id_state .custom-dropdown")
        dropdown.locator(".custom-dropdown-control").click()
        dropdown.locator(f".custom-dropdown-option[data-value='{state}']").click()

    def select_city(self, city):
        dropdown = self.page.locator("#div_id_city .custom-dropdown")
        dropdown.locator(".custom-dropdown-control").click()
        dropdown.locator(f".custom-dropdown-option[data-value='{city}']").click()

    def submit_click(self):
        self.submit_button.click()