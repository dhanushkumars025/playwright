from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.case_records_tpa import CaseRecordsPage
# from pages.admission_page import AdmissionPage
import common
def test_preauth():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        login_page = LoginPage(page)
        login_page.navigate()
        login_page.select_state("TPA")
        login_page.login("suresh@fhpl", "123")
        caserecord = CaseRecordsPage(page)
        caserecord.search_patient(str(common.regno))
        viewdetails=caserecord.open_details()
        viewdetails.approval()
        viewdetails.fill_approval_amounts(1000,1000)
        viewdetails.click_approve()
        page.wait_for_timeout(5000)

