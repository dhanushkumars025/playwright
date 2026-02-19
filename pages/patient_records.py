from pages.view_details import ViewDetailsPage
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
    
    #  with page.expect_popup() as page1_info:
    #     page.get_by_role("button", name="View Details").click()
    # page.wait_for_load_state("load")
    # page1 = page1_info.value

    def initiate_preauth(self, comments):
        self.page.get_by_text("Initiate Preauth").click()
        self.page.locator("#comments").fill(comments)
        self.page.get_by_role("button", name="Initiate Preauth").click()
