from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)


    def login(self, user):
        self.page.wait_for_load_state("load")
        self.page.locator("#grid-state").select_option(user["type"])
        self.page.get_by_role("textbox", name="Email address").fill(user["username"])
        self.page.get_by_role("textbox", name="Password").fill(user["password"])
        self.page.get_by_role("button", name="Sign in").click() 

    def logout(self):
        self.page.click("text=Logout") 
        self.page.wait_for_timeout(5000)   
        self.page.reload()