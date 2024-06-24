import pytest
from playwright.sync_api import sync_playwright, expect
from Locators import Login_locators
from Data import Login_data
from time import sleep
import re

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

def test_OPT(page):
    page.hover(Login_locators.Login().Mousehover_locator)
    sleep(2)
    page.get_by_role("menuitem", name="Operational Tracker").get_by_role("img").click()
    sleep(2)
    expect(page.locator("[id=\"single-spa-application\\:\\@home\\/home\"]")).to_contain_text("Operational Tracker")


