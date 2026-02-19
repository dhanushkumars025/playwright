import re
class view_details_tpa:

    def __init__(self, page):
        self.page = page

    def approval(self):
        self.page.wait_for_load_state("load")
        button=self.button = self.page.locator("div:has-text('Actions')").get_by_text("Approve Preauth")
        button.scroll_into_view_if_needed()
        button.click()
    

    def fill_approval_amounts(self, package_amount, other_amount):

        self.page.locator("div.mt-6 input").fill(str(package_amount))

        self.page.locator("div.mt-4 input").fill(str(other_amount))


    def click_approve(self):
        self.page.locator("div:has-text('Actions')").get_by_role("button", name="Approve").click()
