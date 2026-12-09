from playwright.sync_api import Page, sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.screener.in/")
    print(page.title())
    # press /
    page.keyboard.press("/")
   # type "TCS" in the search box
    page.keyboard.type("TCS")
    page.click("text=TCS - Screener.in")
    page.wait_for_selector("text=TCS - Screener.in")
    page.screenshot(path="1.png")

    #extracting the data
    data = page.query_selector_all("div[class='row']")
    
  

   


    



