from playwright.sync_api import sync_playwright
# Open a Chrom browser and navigate to the Cricbuzz website, click Australia vs New Zealand match, and extract the scorecard data nd take screen shot
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    print(page.title())
    # click on the Australia vs New Zealand match
    page.click("text=Aus vs NZ")
    page.wait_for_selector("text=Australia vs New Zealand")
    page.screenshot(path="cricbuzz_score.png")
    page.close()
  

