from playwright.sync_api import sync_playwright

def test_parabank_homepage_loads():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://parabank.parasoft.com/parabank/index.htm")

        # This is the actual "test" part — it checks something is true
        assert "ParaBank" in page.title()

        browser.close()
