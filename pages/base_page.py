class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, value):
        if isinstance(locator, tuple):
            role, name = locator
            self.page.get_by_role(role, name=name).first.fill(value)
        else:
            self.page.locator(locator).first.fill(value)

    def select_option(self, locator, value):
        self.page.locator(locator).select_option(value)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()
    

    def fill_by_role(self, role, name, value):
        self.page.get_by_role(role, name=name).fill(value)

    def click_by_role(self,locator):
        if isinstance(locator, tuple):
            role, name = locator
            self.page.get_by_role(role, name=name).click()
        else:
            self.page.get_by_role(locator).click()

    def get_text_by_role(self, role, name):
        return self.page.get_by_role(role, name=name).inner_text()