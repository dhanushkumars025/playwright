from testdata.medisep_data import MEDISEP_CASES
from pages.smoke_test_pages import HospitalPreauthPage
from pages.smoke_test_pages import TpaPreauthApprovePage
from pages.smoke_test_pages import HospitalClaimInitiatePage
from pages.smoke_test_pages import TpaClaimApprovePage


def test_001_hospital_preauth(page):

    data = MEDISEP_CASES[0]

    hospital = HospitalPreauthPage(page)

    regno = hospital.initiation(
        data["medisep_no"],
        data["extension"]
    )

    assert regno is not None


def test_002_preauth_approve(page):

    tpa = TpaPreauthApprovePage(page)
    result = tpa.approve_preauth()

    assert result is True

def test_003_claim_initiate(page):

    hospital = HospitalClaimInitiatePage(page)
    result = hospital.initiate_claim()

    assert result is True

def test_004_claim_approve(page):

    tpa = TpaClaimApprovePage(page)
    result = tpa.approve_claim()

    assert result is True