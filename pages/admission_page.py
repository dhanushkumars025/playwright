import pytest
class AdmissionPage:

    def __init__(self, page):
        self.page = page


    def new_admission(self, medisep_no):
        self.page.get_by_text("New admission").click()
        self.page.get_by_role("textbox", name="MEDISEP number").fill(medisep_no)
        self.page.get_by_role("button", name="Search").click()
        self.page.get_by_role("button", name="PHASE 2").click()
        self.page.locator(f"text=UHID{medisep_no}-").nth(2).click()
        self.page.get_by_role("button", name="REGISTER PATIENT").click()
        # self.page.wait_for_load_state("load")

        message = self.page.locator("text=Patient registered").inner_text()
        registration_id = message.split("Registration ID:")[1].strip()     
        return registration_id