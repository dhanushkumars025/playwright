from pages.base_page import BasePage
import re
from utils.runtime_context import RuntimeContext
from variables import global_variables as gv
from pages.common.login_page import LoginPage
from config.credentials import HOSPITAL
from config.credentials import TPA
from locators.hospital_locators import HospitalLocators as hospital_preauth_initate_page_locators
from locators.hospital_locators import HospitalLocators as hospital_claim_initate_page_locators

from locators.tpa_locators import TpaLocators as tpa_preauth_approve_page_locators
from locators.tpa_locators import TpaLocators as tpa_claim_approve_page_locators

class HospitalPreauthPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.loginpage = LoginPage(self.page)

        

    def initiation(self, medisep_no, extension):

        self.loginpage.login(HOSPITAL)

        # hospitalpage = HospitalPreauthPage(self.page)

        regno = self.new_admission(medisep_no, extension)

        print("\n----------------------------------------------")

        print("\n Registered :", regno)

        RuntimeContext.set_value("reg_no", regno)

        self.search_patient(regno)
        popup_page = self.open_details()
        details_page = HospitalPreauthPage(popup_page)

        details_page.save_basic_details()
        details_page.update_planned_days(10, 2)
        details_page.add_diagnosis()
        details_page.add_procedure()
        details_page.initiate_preauth()
       
        return regno

    def new_admission(self, medisep_no,extension):
        self.click(hospital_preauth_initate_page_locators.NEW_ADMISSION)
        self.page.wait_for_load_state("networkidle")
        self.fill(hospital_preauth_initate_page_locators.MEDISEP_INPUT, medisep_no)
        self.click(hospital_preauth_initate_page_locators.SEARCH_BUTTON)
        # self.click(hospital_preauth_initate_page_locators.PHASE2_BUTTON)

        # Dynamic UHID click (kept inside page because it's dynamic)
        full_uhid = f"UHID{medisep_no}-{extension}"

        self.page.get_by_text(full_uhid).click()

        self.click_by_role(hospital_preauth_initate_page_locators.REGISTER_BUTTON)

        message = self.get_text(hospital_preauth_initate_page_locators.SUCCESS_MESSAGE)
        registration_id = message.split("Registration ID:")[1].strip()

        return registration_id

    def search_patient(self, registration_id):
        self.click(hospital_preauth_initate_page_locators.HOME_MENU)
        self.page.wait_for_load_state("load")

        self.click(hospital_preauth_initate_page_locators.PATIENT_RECORDS_MENU)
        self.page.wait_for_load_state("load")
        # self.page.pause()

        self.page.locator(hospital_preauth_initate_page_locators.SEARCH_INPUT).nth(0).fill(registration_id)
        self.click(hospital_preauth_initate_page_locators.SEARCH_SUBMIT)


    def open_details(self):
        with self.page.expect_popup() as popup_info:
            self.click_by_role(hospital_preauth_initate_page_locators.VIEW_DETAILS_BUTTON)

        popup_page = popup_info.value
        popup_page.wait_for_load_state("load")
        return popup_page


    def save_basic_details(self):
        self.fill(hospital_preauth_initate_page_locators.GRID_PASSWORD, "test")
        self.click(hospital_preauth_initate_page_locators.SAVE_TEXT)


    def update_planned_days(self, hospital_days, icu_days):
        self.page.wait_for_timeout(3000)
        self.page.locator(hospital_preauth_initate_page_locators.PLANNED_ICON).first.click()
        self.click(hospital_preauth_initate_page_locators.PLANNED_TAB)

        self.fill(hospital_preauth_initate_page_locators.HOSPITAL_DAYS, str(hospital_days))
        self.fill(hospital_preauth_initate_page_locators.ICU_DAYS, str(icu_days))

        self.click(hospital_preauth_initate_page_locators.GENERAL_TEXT)
        self.click_by_role(hospital_preauth_initate_page_locators.SAVE_BUTTON)

        self.page.wait_for_load_state("load")
        # self.page.pause()


    def add_diagnosis(self):
        self.page.wait_for_timeout(3000)
        self.click(hospital_preauth_initate_page_locators.ADD_BUTTON)

        self.page.locator(hospital_preauth_initate_page_locators.GRID_STATE).select_option(
            "fba91e26e3e3ff2bea43a4c7594ead81"
        )

        self.fill(hospital_preauth_initate_page_locators.DR_ILLNESS, "test")
        self.fill(hospital_preauth_initate_page_locators.DR_CRITICAL, "test")

        self.fill(hospital_preauth_initate_page_locators.NUMBER_OF_DAYS, "2")

        self.fill(hospital_preauth_initate_page_locators.PROVISIONAL_DIAGNOSIS, "tewst")
        self.fill(hospital_preauth_initate_page_locators.ICD_PD, "A.10R")

        self.click_by_role(hospital_preauth_initate_page_locators.SAVE_BUTTON)

        self.page.wait_for_load_state("load")


    def add_procedure(self):
        # self.page.pause()
        self.page.wait_for_timeout(3000)
        self.click(hospital_preauth_initate_page_locators.ADD_PACKAGE_BUTTON)

        self.page.locator(hospital_preauth_initate_page_locators.PROCEDURE_SELECT).select_option("56")
        self.page.locator(hospital_preauth_initate_page_locators.PROCEDURE_ITEM).click()

        self.click_by_role(hospital_preauth_initate_page_locators.SAVE_BUTTON)

        self.page.wait_for_load_state("load")


    def initiate_preauth(self):
        self.page.wait_for_timeout(3000)
        self.page.locator("div").filter(
            has_text=hospital_preauth_initate_page_locators.INITIATE_PREAUTH_TEXT
        ).click()
        self.page.locator(hospital_preauth_initate_page_locators.COMMENTS).wait_for(state="visible")
        self.fill(hospital_preauth_initate_page_locators.COMMENTS, "testfddfa")

        self.click_by_role(hospital_preauth_initate_page_locators.INITIATE_PREAUTH_BUTTON)

        self.page.wait_for_load_state("load")
        # self.page.click("text=Logout") 
        self.page.wait_for_timeout(5000)   
        # self.page.reload()

        

class HospitalClaimInitiatePage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.loginpage = LoginPage(self.page)

    def initiate_claim(self):

        # Login Hospital
        self.loginpage.login(HOSPITAL)

        # Navigate
        self.click(hospital_claim_initate_page_locators.PATIENT_RECORDS_MENU)

        # Fetch reg_no from runtime context
        reg_no = RuntimeContext.get_value("reg_no")

        print(" Initiating Claim for:", reg_no)

        # Search case
        self.page.locator(hospital_claim_initate_page_locators.SEARCH_BOX).first.fill(reg_no)
        self.click(hospital_claim_initate_page_locators.SEARCH_BUTTON)

        # Open popup
        with self.page.expect_popup() as popup_info:
            self.click_by_role(hospital_claim_initate_page_locators.VIEW_DETAILS_BUTTON)

        popup = popup_info.value

        claim = HospitalClaimInitiatePage(popup)


        claim.perform_claim_initiate()
        print(" Claim Initiated: ",reg_no)
        return True


    def perform_claim_initiate(self):

        self.click(hospital_claim_initate_page_locators.INITIATE_CLAIM_TEXT)
        self.page.wait_for_timeout(3000)

        self.click(hospital_claim_initate_page_locators.DISCHARGE_TAB)

        self.fill(hospital_claim_initate_page_locators.COMMENTS, "test")

        self.click_by_role(hospital_claim_initate_page_locators.INITIATE_CLAIM_BUTTON)
        




class TpaPreauthApprovePage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.loginpage = LoginPage(self.page)


    def approve_preauth(self):

        # Step 1: Login
        self.loginpage.login(TPA)

        # Step 2: Navigate
        self.click(tpa_preauth_approve_page_locators.CASE_RECORDS_MENU)

        # Step 3: Fetch dynamic reg_no
        reg_no = RuntimeContext.get_value("reg_no")

        if not reg_no:
            raise Exception("Reg No not available. Run initiation first.")

        print(" Approving for Reg No:", reg_no)

        self.search_case(reg_no)

        # Step 4: Open popup
        popup_page = self.open_case_details()

        # Step 5: Perform approval inside popup
        popup = TpaPreauthApprovePage(popup_page)
        popup.perform_approval()
        return True


    # ---------------------------
    # Helper Methods
    # ---------------------------

    def search_case(self, reg_no):
        self.fill(tpa_preauth_approve_page_locators.SEARCH_BOX, reg_no)
        self.click_by_role(tpa_preauth_approve_page_locators.SEARCH_BUTTON)


    def open_case_details(self):
        with self.page.expect_popup() as popup_info:
            self.click_by_role(tpa_preauth_approve_page_locators.VIEW_DETAILS_BUTTON)

        popup = popup_info.value
        popup.wait_for_load_state("load")
        return popup


    def perform_approval(self):
        self.click(tpa_preauth_approve_page_locators.APPROVE_PREAUTH_TEXT)
        self.fill_by_role(*tpa_preauth_approve_page_locators.AMOUNT_INPUT, value="14343")
        self.fill(tpa_preauth_approve_page_locators.COMMENTS, "test")
        self.click_by_role(tpa_preauth_approve_page_locators.APPROVE_BUTTON)
       





class TpaClaimApprovePage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.loginpage = LoginPage(self.page)

    def approve_claim(self):

        # Login TPA
        self.loginpage.login(TPA)

        # Navigate
        self.click(tpa_claim_approve_page_locators.CASE_RECORDS_MENU)

        # Fetch reg_no
        reg_no = RuntimeContext.get_value("reg_no")

        print(" Approving Claim for:", reg_no)

        # Search
        self.page.locator(tpa_claim_approve_page_locators.SEARCH_BOX).first.fill(reg_no)

        self.click_by_role(tpa_claim_approve_page_locators.SEARCH_BUTTON)

        # Open popup
        with self.page.expect_popup() as popup_info:
            self.click_by_role(tpa_claim_approve_page_locators.VIEW_DETAILS_BUTTON)

        popup = popup_info.value

        claim = TpaClaimApprovePage(popup)

        claim.perform_claim_approval()

        print(" Claim Approved: ",reg_no)
        print("------------------------------------------------------")

        return True


    def perform_claim_approval(self):

        self.click(tpa_claim_approve_page_locators.APPROVE_CLAIM_TEXT)
        # self.page.pause()

        self.click(tpa_claim_approve_page_locators.PACKAGE_AMOUNT_SECTION)

        self.fill(tpa_claim_approve_page_locators.AMOUNT_INPUT, value="10000")

        self.fill(tpa_claim_approve_page_locators.COMMENTS, "test")

        # self.click_by_role(loc.APPROVE_BUTTON)
        self.click_by_role(("button", "Approve"))
        self.page.wait_for_timeout(3000)

        
