from playwright.sync_api import sync_playwright
from pages.admission_page import AdmissionPage
from pages.patient_records import PatientRecordsPage
from pages.login_page import LoginPage
import common

def test_preauth():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.select_state("HOSP")
        login_page.login("hgmhservices@gmail.com", "123")
        records_page = PatientRecordsPage(page)
        records_page.search_patient(common.regno)     
        records_page.open_details()  
        records_page.initiate_claim("test")
        page.pause()
        context.close()
        browser.close()