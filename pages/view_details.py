import re
class ViewDetailsPage:

    def __init__(self, page):
        self.page = page

    def save_basic_details(self):
        self.page.locator("#grid-password").fill("test")
        self.page.get_by_text("Save").click()

    def update_planned_days(self, hospital_days, icu_days):
        self.page.locator("p > .w-5").first.click()
        self.page.get_by_text("PLANNED").click()

        self.page.locator("#hospital_days").fill(str(hospital_days))
        self.page.locator("#icu_days").fill(str(icu_days))

        self.page.get_by_text("General").click()
        self.page.get_by_role("button", name="Save").click()
        self.page.wait_for_load_state("load")
        self.page.pause()

    def add_diagnosis(self):
        procedure = self.page.get_by_role("button", name="Add").first
        procedure.wait_for(state="visible")
        procedure.scroll_into_view_if_needed()
        procedure.click()
        self.page.pause()
        self.page.locator("#grid-state").select_option("fba91e26e3e3ff2bea43a4c7594ead81")
        self.page.locator("#dr_illness").click()
        self.page.locator("#dr_illness").fill("test")
        self.page.locator("#dr_critical").click()
        self.page.locator("#dr_critical").fill("test")
        self.page.get_by_role("textbox", name="Number of days").click()
        self.page.get_by_role("textbox", name="Number of days").fill("2")
        self.page.locator("#provisional_diagnosis").click()
        self.page.locator("#provisional_diagnosis").fill("tewst")
        self.page.locator("#icd_pd").click()
        self.page.locator("#icd_pd").fill("A.10R")
        self.page.get_by_role("button", name="Save").click()
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2000)

    #     self.page.get_by_role("button", name="Add").click()
    #     self.page.locator("#grid-state").select_option("38")
    #     self.page.get_by_text("Select Procedure").first.click()
    #     self.page.get_by_role("button", name="Save").click()
    def add_procedure(self):
        self.page.locator("#add-button-package").click()
        
        self.page.locator("#grid-state").select_option("56")
        self.page.locator("div:nth-child(25) > .text-indigo-600 > p").click()
        self.page.get_by_role("button", name="Save").click()
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2000)

    def initiate_preauth(self):
        self.page.locator("div").filter(has_text=re.compile(r"^Initiate Preauth$")).click()
        self.page.locator("#comments").click()
        self.page.locator("#comments").fill("testfddfa")
        self.page.get_by_role("button", name="Initiate Preauth").click()
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(5000)