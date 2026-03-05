import pytest
from playwright.sync_api import sync_playwright
from variables import global_variables as gv

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:

        browser_type = getattr(p, gv.usebrowser)
        browser = browser_type.launch(headless=gv.headless)

        context = browser.new_context()
        page = context.new_page()
        page.goto(gv.BASE_URL)

        yield page

        browser.close()


@pytest.fixture(scope="session")
def browser_factory():

    playwright = sync_playwright().start()

    browser_type = getattr(playwright, gv.usebrowser)

    def launch():
        browser = browser_type.launch(headless=gv.headless)
        context = browser.new_context()
        page = context.new_page()
        page.goto(gv.BASE_URL)
        return browser, context, page

    yield launch

    playwright.stop()
