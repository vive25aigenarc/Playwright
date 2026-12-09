from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://en.wikipedia.org/wiki/Quality_management_system")
    print(page.title())
    page.screenshot(path="Screenshot.png")
    browser.close()

    