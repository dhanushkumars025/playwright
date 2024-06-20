# tests/test_login.py
import pytest
from playwright.sync_api import sync_playwright, expect
# from Locators import Login_locators
# from Data import Login_data
from time import sleep

@pytest.fixture(scope="session")
def browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()
    playwright.stop()

@pytest.fixture(scope="function")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_login(page):
    page.goto("http://10.10.12.54:9000/login")
    sleep(2)
    page.fill('//*[@id="Login-Email"]', 'pushp@revolite.io')
    sleep(2)
    page.fill('//*[@id="Login-password"]', '123456')
    sleep(2)
    page.click('//*[@id="form"]/div[5]/button/span')
    sleep(3)
    expect(page.locator("[id=\"single-spa-application\\:\\@home\\/home\"]")).to_contain_text("NoticeBoard")
    # title = page.title()
    # assert title == 'Ofistra'
