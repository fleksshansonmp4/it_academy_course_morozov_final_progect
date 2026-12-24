import pytest

@pytest.mark.drag_and_drop
@pytest.mark.smoke
def test_drag_and_drop_on_page(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.check_drag_and_drop_on_page()

@pytest.mark.drag_and_drop
@pytest.mark.smoke
def test_drag_and_drop_names(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.check_drag_and_drop_names()

@pytest.mark.drag_and_drop
@pytest.mark.smoke
def test_drag_in_drop(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.drag_in_drop()
    drag_and_drop_page.check_drag_in_drop()

@pytest.mark.drag_and_drop
@pytest.mark.regression
@pytest.mark.negative
def test_drag_not_in_drop(drag_and_drop_page):
    drag_and_drop_page.open()
    drag_and_drop_page.drag_not_in_drop()
    drag_and_drop_page.check_drag_not_in_drop()