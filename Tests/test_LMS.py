# tests/test_login.py
import pytest
from playwright.sync_api import sync_playwright, expect
from Locators import Login_locators
from Data import Login_data
from time import sleep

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

    
def test_LMS(page):
    # test_login(page)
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
    page.get_by_title("-06-21").locator("div").click()
    sleep(2)
    page.get_by_title("-06-28").locator("div").click()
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
