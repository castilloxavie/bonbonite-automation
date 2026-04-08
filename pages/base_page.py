class BasePage:
    def __init__(self, page):
        self.page = page

    def open_url(self, url):
        self.page.goto(url)

    def click(self, selector):
        self.page.locator(selector).click()

    def fill(self, selector, text):
        self.page.locator(selector).fill(text)

    def get_text(self, selector):
        return self.page.locator(selector).inner_text()

    def get_value(self, selector):
        return self.page.locator(selector).input_value()

    def is_visible(self, selector):
        return self.page.locator(selector).is_visible()

    def wait_for_selector(self, selector, state="visible"):
        self.page.locator(selector).wait_for(state=state)

    def wait_for_url(self, url_or_pattern):
        self.page.wait_for_url(url_or_pattern)

    def hover(self, selector):
        self.page.locator(selector).hover()

    def check(self, selector):
        self.page.locator(selector).check()

    def select_option(self, selector, value):
        self.page.locator(selector).select_option(value)

    def screenshot(self, path):
        self.page.screenshot(path=path)
