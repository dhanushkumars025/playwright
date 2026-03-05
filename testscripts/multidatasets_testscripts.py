from testdata.medisep_data import MEDISEP_CASES
from pages.smoke_test_pages import HospitalPreauthPage
from pages.smoke_test_pages import TpaPreauthApprovePage
from pages.smoke_test_pages import HospitalClaimInitiatePage
from pages.smoke_test_pages import TpaClaimApprovePage


def test_001_multiple_datasets(browser_factory):

    for data in MEDISEP_CASES:

        # ---------- HOSPITAL INITIATE ----------
        browser, context, page = browser_factory()

        hospital = HospitalPreauthPage(page)

        regno = hospital.initiation(
            data["medisep_no"],
            data["extension"]
        )

        assert regno is not None

        browser.close()


        # ---------- TPA APPROVE ----------
        browser, context, page = browser_factory()

        tpa = TpaPreauthApprovePage(page)

        result = tpa.approve_preauth()

        assert result is True

        browser.close()


        #-------- Claim Initiate ----------------

        browser, context, page = browser_factory()

        hospital = HospitalClaimInitiatePage(page)
        result = hospital.initiate_claim()

        assert result is True

        browser.close()

        #------------------ Claim Approve -------

        browser, context, page = browser_factory()

        tpa = TpaClaimApprovePage(page)

        result = tpa.approve_claim()

        assert result is True

        browser.close()