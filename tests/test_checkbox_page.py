import pytest

@pytest.mark.checkboxes
@pytest.mark.smoke
def test_one_checkbox_on_page(checkbox_page):
    checkbox_page.open()
    checkbox_page.check_one_checkbox_on_page()

@pytest.mark.checkboxes
@pytest.mark.smoke
def test_label_text(checkbox_page):
    checkbox_page.open()
    checkbox_page.check_checkbox_label()

@pytest.mark.checkboxes
@pytest.mark.smoke
def test_checkbox_switch_state(checkbox_page):
    checkbox_page.open()

    checkbox_page.switch_state_to_checked_checkbox()
    checkbox_page.check_checked_state_checkbox()

    checkbox_page.switch_state_to_uncheck_checkbox()
    checkbox_page.check_unchecked_state_checkbox()

@pytest.mark.checkboxes
@pytest.mark.smoke
def test_enable_submit_button(checkbox_page):
    checkbox_page.open()
    checkbox_page.check_enable_submit_button()

@pytest.mark.checkboxes
@pytest.mark.smoke
def test_submit_with_checked_checkbox(checkbox_page):
    checkbox_page.open()
    checkbox_page.switch_state_to_checked_checkbox()
    checkbox_page.click_submit_button()
    checkbox_page.check_visible_result_text()

@pytest.mark.checkboxes
@pytest.mark.smoke
@pytest.mark.negative
def test_submit_with_unchecked_checkbox(checkbox_page):
    checkbox_page.open()
    checkbox_page.switch_state_to_uncheck_checkbox()
    checkbox_page.click_submit_button()
    checkbox_page.check_not_visible_result_text()