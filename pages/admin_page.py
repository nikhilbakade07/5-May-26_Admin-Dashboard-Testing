from playwright.sync_api import Page

class AdminPage:
    def __init__(self, page: Page):
        self.page = page
        # Using the modules confirmed in your webpage search
        self.table_url = "https://the-internet.herokuapp.com/"
        self.dynamic_load_url = "https://the-internet.herokuapp.com/"
        self.row_selector = "table tbody tr"

    def navigate_to_table(self):
        self.page.goto(self.table_url)

    def get_row_count(self):
        return self.page.locator(self.row_selector).count()

    def get_cell_text(self, row_index, col_index):
        return self.page.locator(self.row_selector).nth(row_index).locator("td").nth(col_index).inner_text()
