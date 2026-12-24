import pytest

@pytest.mark.textarea
@pytest.mark.smoke
def test_textarea_label(textarea_page):
    textarea_page.open()
    textarea_page.check_textarea_label()

@pytest.mark.textarea
@pytest.mark.smoke
def test_textarea_required(textarea_page):
    textarea_page.open()
    textarea_page.check_textarea_required()

@pytest.mark.textarea
@pytest.mark.regress
@pytest.mark.parametrize("text",[
    "ZXC",
    "ЯЧС",
    "1234",
    "!@#$%^&*()",
    "line1\nline2"
])
def test_textarea_input_text(textarea_page, text):
    textarea_page.open()
    textarea_page.fill_textarea(text)
    textarea_page.check_text_in_textarea_after_fill(text)


@pytest.mark.textarea
@pytest.mark.regress
@pytest.mark.negative
def test_submit_empty_text(textarea_page):
    textarea_page.open()
    textarea_page.check_not_visible_text_result()

@pytest.mark.textarea
@pytest.mark.smoke
def test_submit_text(textarea_page):
    textarea_page.open()
    textarea_page.fill_textarea("Test text 123")
    textarea_page.click_submit()
    textarea_page.check_visible_text_result()
    textarea_page.check_text_in_result("Test text 123")