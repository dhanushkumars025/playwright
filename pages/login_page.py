class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("http://10.10.12.87:3000/")
        self.page.wait_for_load_state("load")

    def select_state(self, state):
        self.page.locator("#grid-state").select_option(state)

    def login(self, email, password):
        self.page.get_by_role("textbox", name="Email address").fill(email)
        self.page.get_by_role("textbox", name="Password").fill(password)
        self.page.get_by_role("button", name="Sign in").click()
        self.page.wait_for_load_state("load")