import re
class HospitalLocators:

    # New Admission
    NEW_ADMISSION = "text=New admission"
    MEDISEP_INPUT = "//input"
    SEARCH_BUTTON = "button:has-text('Search')"
    PHASE2_BUTTON = "button:has-text('PHASE 2')"
    REGISTER_BUTTON = ("button", "REGISTER PATIENT")
    SUCCESS_MESSAGE = "text=Patient registered"

    # Patient Search
    HOME_MENU = "text=Home"
    PATIENT_RECORDS_MENU = "text=Patient Records"
    SEARCH_INPUT = "input[id='grid-password']"
    SEARCH_SUBMIT = "button:has-text('SEARCH')"

     # ---- View Details ----
    VIEW_DETAILS_BUTTON = ("button", "View Details")

    # ---- Basic Details ----
    GRID_PASSWORD = "#grid-password"
    SAVE_TEXT = "text=Save"

    # ---- Planned Section ----
    PLANNED_ICON = "p > .w-5"
    PLANNED_TAB = "text=PLANNED"
    HOSPITAL_DAYS = "#hospital_days"
    ICU_DAYS = "#icu_days"
    GENERAL_TEXT = "text=General"
    SAVE_BUTTON = ("button", "Save")

    # ---- Diagnosis ----
    # ADD_TREATMENT_BUTTON = "#add-button-Treatment"
    ADD_BUTTON = "#add-button-Treatment"
    GRID_STATE = "#grid-state"
    DR_ILLNESS = "#dr_illness"
    DR_CRITICAL = "#dr_critical"
    NUMBER_OF_DAYS = ("textbox", "Number of days")
    PROVISIONAL_DIAGNOSIS = "#provisional_diagnosis"
    ICD_PD = "#icd_pd"

    # ---- Procedure ----
    ADD_PACKAGE_BUTTON = "#add-button-package"
    PROCEDURE_SELECT = "#grid-state"
    PROCEDURE_ITEM = "div:nth-child(25) > .text-indigo-600 > p"

    # ---- Initiate Preauth ----
    INITIATE_PREAUTH_TEXT = re.compile(r"^Initiate Preauth$")
    COMMENTS = "#comments"
    INITIATE_PREAUTH_BUTTON = ("button", "Initiate Preauth")


    #-------Claim Locators----------
    SEARCH_BOX = "#grid-password"
    INITIATE_CLAIM_TEXT = "text=Initiate Claim"
    # DISCHARGE_TAB = "text=DISCHARGE"
    # DISCHARGE_TAB = ("text", "DISCHARGE")
    DISCHARGE_TAB = "text=DISCHARGE >> nth=0"
    INITIATE_CLAIM_BUTTON = ("button", "Initiate Claim")
