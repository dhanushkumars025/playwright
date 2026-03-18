from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.admission_page import AdmissionPage
from pages.patient_records import PatientRecordsPage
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

        admission_page = AdmissionPage(page)
        registration_id = admission_page.new_admission("1765626")

        records_page = PatientRecordsPage(page)
        records_page.search_patient(registration_id)
        print("registration_id : ",registration_id)
        common.regno=registration_id
        view_details = records_page.open_details()

        view_details.save_basic_details()
        view_details.update_planned_days(10, 2)
        view_details.add_diagnosis()
        view_details.add_procedure()

        view_details.initiate_preauth();

        browser.close()
