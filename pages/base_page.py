from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def click_element(self, selector):
        self.page.wait_for_selector(selector)
        self.page.click(selector)

    def fill_input(self, selector, text):
        self.page.locator(selector).fill(text)
