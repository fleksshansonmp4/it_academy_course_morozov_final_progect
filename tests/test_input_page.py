import pytest


@pytest.mark.inputs
@pytest.mark.negative
@pytest.mark.regression
def test_submit_empty_text_string(input_page):
    input_page.open()
    input_page.press_enter()
    input_page.result_text_not_visible()


@pytest.mark.inputs
@pytest.mark.smoke
def test_submit_correct_text_string(input_page):
    input_page.open()
    input_page.fill_string("qwerty")
    input_page.press_enter()
    input_page.check_result("qwerty")


@pytest.mark.inputs
@pytest.mark.regression
@pytest.mark.parametrize("text",[
    "abc",
    "ABC a",
    "abc123",
    "a_b-c a",
    "12345"
])
def test_submit_input_with_valid_chars(input_page, text):
    input_page.open()
    input_page.fill_string(text)
    input_page.press_enter()
    input_page.check_result(text)


@pytest.mark.inputs
@pytest.mark.negative
@pytest.mark.smoke
@pytest.mark.parametrize("text", [
    "кириллица",
    "space space",
    "afsdaf!",
    "afsdaf@",
    "afsdaf$",
    "afsdaf.",
    "afsdaf,"
])
def test_submit_input_with_invalid_chars(input_page, text):
    input_page.open()
    input_page.fill_string(text)
    input_page.press_enter()
    input_page.check_invalid_chars()


@pytest.mark.inputs
@pytest.mark.negative
@pytest.mark.regression
def test_submit_inputs_lower_minimum_chars(input_page):
    input_page.open()
    input_page.fill_string("a")
    input_page.press_enter()
    input_page.check_min_valid_chars()


@pytest.mark.inputs
@pytest.mark.regression
def test_submit_inputs_minimum_chars(input_page):
    input_page.open()
    input_page.fill_string("aa")
    input_page.press_enter()
    input_page.check_result("aa")


@pytest.mark.inputs
@pytest.mark.regression
def test_submit_inputs_maximum_chars(input_page):
    input_page.open()
    input_page.fill_string("a" * 25)
    input_page.press_enter()
    input_page.check_result("a" * 25)


@pytest.mark.inputs
@pytest.mark.regression
@pytest.mark.negative
def test_submit_inputs_upper_maximum_chars(input_page):
    input_page.open()
    input_page.fill_string("a" * 26)
    input_page.press_enter()
    input_page.check_max_valid_chars()


@pytest.mark.inputs
@pytest.mark.regression
def test_submit_inputs_between_min_max_chars(input_page):
    input_page.open()
    input_page.fill_string("a" * 13)
    input_page.press_enter()
    input_page.check_result("a" * 13)