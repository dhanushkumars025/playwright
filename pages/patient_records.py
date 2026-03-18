from pages.view_details import ViewDetailsPage
import re
class PatientRecordsPage:

    def __init__(self, page):
        self.page = page

    def search_patient(self, registration_id):
        self.page.get_by_text("Home").click()
        self.page.wait_for_load_state("load")
        self.page.get_by_text("Patient Records").click()
        # self.page.locator("#grid-password").fill(str(registration_id))
        # self.page.get_by_role("button", name="SEARCH").click()
        self.page.wait_for_load_state("load")
        self.page.locator("input[id='grid-password']").nth(0).click()
        self.page.locator("input[id='grid-password']").nth(0).fill(registration_id)
        self.page.get_by_role("button", name="SEARCH").click()

    def open_details(self):
        with self.page.expect_popup() as popup_info:
            self.page.get_by_role("button", name="View Details").click()
            self.page.wait_for_load_state("load")
            popup_page = popup_info.value
            popup_page.wait_for_load_state("load")
            return ViewDetailsPage(popup_page)
        

    def initiate_preauth(self, comments):
        self.page.get_by_text("Initiate Preauth").click()
        self.page.locator("#comments").fill(comments)
        self.page.get_by_role("button", name="Initiate Preauth").click()


    def initiate_claim(self,comment):
        button=self.page.get_by_text("Initiate Claim")
        button.scroll_into_view_if_needed()
        button.click()
        self.page.get_by_text("DISCHARGE", exact=True).click()
        self.page.locator("#comments").click()
        self.page.locator("#comments").fill(str(comment))
        self.page.get_by_role("button", name="Initiate Claim").click()
