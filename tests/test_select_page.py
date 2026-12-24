import pytest

@pytest.mark.select
@pytest.mark.smoke
def test_select_label(select_page):
    select_page.open()
    select_page.check_select_label()

@pytest.mark.select
@pytest.mark.smoke
def test_select_have_required(select_page):
    select_page.open()
    select_page.check_required_select()

@pytest.mark.select
@pytest.mark.regression
@pytest.mark.parametrize("text", [
    "Python",
    "Ruby",
    "JavaScript",
    "Java",
    "C#"
])
def test_choose_in_select(select_page, text):
    select_page.open()
    select_page.check_print_value_in_select(text)

@pytest.mark.select
@pytest.mark.regression
@pytest.mark.negative
def test_submit_without_choose_select(select_page):
    select_page.open()
    select_page.click_submit_button()
    select_page.check_not_visible_result_text()

@pytest.mark.select
@pytest.mark.regression
@pytest.mark.parametrize("text", [
    "Python",
    "Ruby",
    "JavaScript",
    "Java",
    "C#"
])
def test_submit_with_choose_select(select_page, text):
    select_page.open()
    select_page.choose_in_select(text)
    select_page.click_submit_button()
    select_page.check_visible_result_text()
    select_page.check_select_and_result_text(text)