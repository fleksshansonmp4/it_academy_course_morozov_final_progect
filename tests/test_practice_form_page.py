import pytest

def test_fill_form(practice_form_page):
    practice_form_page.open()
    practice_form_page.fill_first_name("Name")
    practice_form_page.fill_last_name("Surname")
    practice_form_page.fill_email("email@gmail.com")
    practice_form_page.select_gender(1)
    practice_form_page.fill_mobile("0123456789")
    practice_form_page.fill_calendar("2020-02-02")
    practice_form_page.fill_subject("History")
    practice_form_page.fill_hobby(1)
    practice_form_page.fill_picture("C:\\Users\\Danila\\Desktop\\Курсы.Итоговый проект\\image.png")
    practice_form_page.fill_address("Address, 12")
    practice_form_page.select_state("NCR")
    practice_form_page.select_city("Delhi")
    practice_form_page.page.pause()