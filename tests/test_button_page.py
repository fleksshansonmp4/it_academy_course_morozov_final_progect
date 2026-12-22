import pytest

@pytest.mark.buttons
@pytest.mark.smoke
def test_default_state_button(button_page):
    button_page.open()
    button_page.check_submit_button_disabled()


@pytest.mark.buttons
@pytest.mark.smoke
def test_check_enable_disable_swap_button(button_page):
    button_page.open()

    button_page.select_state_change_enable()
    button_page.check_submit_button_enabled()

    button_page.select_state_change_disable()
    button_page.check_submit_button_disabled()


@pytest.mark.buttons
@pytest.mark.smoke
def test_fast_swap_state_button(button_page):
    button_page.open()

    button_page.select_state_change_enable()
    button_page.check_submit_button_enabled()


@pytest.mark.buttons
@pytest.mark.smoke
def test_click_enabled_button(button_page):
    button_page.open()

    button_page.select_state_change_enable()
    button_page.click_button_submit()
    button_page.check_visible_result_text()


@pytest.mark.buttons
@pytest.mark.smoke
@pytest.mark.negative
def test_click_disabled_button(button_page):
    button_page.open()

    button_page.check_submit_button_disabled()
    button_page.check_not_visible_result_text()