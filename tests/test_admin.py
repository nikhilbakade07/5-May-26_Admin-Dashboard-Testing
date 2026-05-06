import pytest
from pages.admin_page import AdminPage
from playwright.sync_api import expect


# 1. Dynamic Table Validation
def test_dynamic_table_data(page):
    admin = AdminPage(page)
    admin.navigate_to_table()

    # Task: Verify row count
    assert admin.get_row_count() == 10

    # Task: Validate data correctness (Row 0, Col 2)
    # The site generates pattern: "Adipisci[row_index]"
    assert "Adipisci0" in admin.get_cell_text(0, 2)


# 2. Drag & Drop Functionality
def test_drag_and_drop_action(page):
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")

    box_a = page.locator("#column-a")
    box_b = page.locator("#column-b")

    # Task: Drag A onto B
    box_a.drag_to(box_b)

    # Verify: Headers swap (A becomes B)
    expect(box_a).to_have_text("B")
    expect(box_b).to_have_text("A")


# 3. Bulk Actions (Checkboxes)
def test_bulk_checkbox_actions(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")

    # Task: Ensure all are checked (Bulk select simulation)
    for i in range(checkboxes.count()):
        if not checkboxes.nth(i).is_checked():
            checkboxes.nth(i).check()

    # Validate: All affected
    for i in range(checkboxes.count()):
        assert checkboxes.nth(i).is_checked()


# 4. Async Loading (Dynamic UI behavior)
def test_async_loading_element(page):
    admin = AdminPage(page)
    admin.navigate_to_loading()

    # Task: Handle dynamic loading
    page.get_by_role("button", name="Start").click()

    # Verify behavior: Wait for hidden text to appear
    finish_text = page.locator("#finish h4")
    expect(finish_text).to_be_visible(timeout=10000)
    assert finish_text.inner_text() == "Hello World!"
