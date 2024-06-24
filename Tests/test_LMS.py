import pytest
from playwright.sync_api import sync_playwright, expect
from Locators import Login_locators
from Data import Login_data
from time import sleep
import re
import pyautogui

# @pytest.fixture(scope="session")
# def playwright():
#     with sync_playwright() as playwright_instance:
#         yield playwright_instance


@pytest.fixture(scope="session")
def browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()
    playwright.stop()

@pytest.fixture(scope="session")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()


@pytest.mark.usefixtures("browser")
def test_login(page):
    page.goto(Login_locators.Login().url)
    sleep(2)
    page.fill(Login_locators.Login().Email_locator, Login_data.login_data().Username)
    sleep(2)
    page.fill(Login_locators.Login().Password_locator, Login_data.login_data().Password)
    sleep(2)
    page.click(Login_locators.Login().Login_locator)
    sleep(3)
    expect(page.locator(Login_locators.Login().NoticeBoard_locator)).to_contain_text("NoticeBoard")
    sleep(3)


def test_LMS(page):
    sleep(2)
    page.get_by_text("Admin").click()
    sleep(2)
    page.get_by_text("Employee", exact=True).click()
    sleep(2)
    page.hover(Login_locators.Login().Mousehover_locator)
    sleep(2)
    page.get_by_role("menuitem", name="LMS").get_by_role("img").click()
    sleep(2)
    expect(page.locator("[id=\"single-spa-application\\:\\@home\\/home\"]")).to_contain_text("Leave Management")
    sleep(2)
    page.get_by_role("link", name="My Request").click()
    sleep(2)
    page.get_by_text("New").click()
    sleep(2)
    page.locator("#leaveType").click()
    sleep(2)
    page.get_by_title("Leave").click()
    sleep(2)
    page.locator("#leavePeriod").click()
    sleep(2)
    page.get_by_text("Multiple Days").click()
    sleep(2)
    page.get_by_placeholder("Start date").click()
    sleep(2)
    page.get_by_title("-07-11").locator("div").click()
    sleep(2)
    page.get_by_title("-07-18").locator("div").click()
    sleep(2)
    page.get_by_label("General Leave").check()
    sleep(2)
    page.locator("#leaveReason").click()
    sleep(2)
    page.locator("#leaveReason").fill("Personal reasons")
    sleep(2)
    page.locator(".ant-select-selection-overflow").first.click()
    sleep(2)
    page.get_by_title("Gladson Jebadurai").click()
    sleep(2)
    page.locator(".notifiersSelectList > .ant-form-item > .ant-row > .ant-col > .ant-form-item-control-input > .ant-form-item-control-input-content > .ant-select > .ant-select-selector > .ant-select-selection-overflow").click()
    sleep(2)
    pyautogui.press("enter")
    sleep(2)
    pyautogui.press("down")
    sleep(2)
    pyautogui.press("enter")
    sleep(2)
    pyautogui.press("down")
    sleep(2)
    pyautogui.press("enter")
    sleep(5)
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    sleep(3)
    page.locator('//*[@id="single-spa-application:@revolite/lms"]/div[2]/div/div/div[2]/div/form/div[2]/div/div/div[2]/button').click()
    sleep(10)


def test_LMS1(page):
    sleep(2)
    page.locator("[id=\"single-spa-application\\:\\@home\\/home\"]").get_by_text("Employee").click()
    sleep(2)
    page.get_by_text("Admin", exact=True).click()
    sleep(2)
    page.hover(Login_locators.Login().Mousehover_locator)
    sleep(3)
    page.get_by_role("menuitem", name="LMS").get_by_role("img").click()
    sleep(2)
    page.get_by_role("link", name="LMS").click()
    sleep(2)
    page.get_by_role("link", name="Report").click()
    sleep(2)
    page.get_by_role("link", name="Configuration").click()
    sleep(2)
    page.get_by_role("link", name="Submit Attendence").click()
    sleep(2)
    page.get_by_text("History").click()
    sleep(2)
    page.get_by_role("link", name="Report").click()
    sleep(2)
    page.get_by_text("Approved").click()
    sleep(2)
    page.get_by_text("Rejected").click()
    sleep(2)
    page.get_by_text("Cancelled").click()
    sleep(2)
    page.get_by_text("Pending").click()
    sleep(2)
    page.locator("div").filter(has_text=re.compile(r"^Requested By:Arockia Pushparaj$")).first.click()
    sleep(2)
    page.get_by_role("button", name="Approve").click()
    sleep(2)
    page.get_by_label("Approve").get_by_role("button", name="Approve").click()
    sleep(2)


