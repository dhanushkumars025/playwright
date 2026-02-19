from pages.view_details_tpa import view_details_tpa
class CaseRecordsPage:

    def __init__(self, page):
        self.page = page

    def search_patient(self, registration_id):
        self.page.get_by_text("Case Records").click()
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
            return view_details_tpa(popup_page)
   
