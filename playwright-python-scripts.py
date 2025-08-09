from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")

    # Accept cookies if popup appears
    try:
        page.click("text=Accept all")
    except:
        pass

    # Search for "Playwright Python"
    search=page.wait_for_selector('textarea[name="q"]')
    search.click()
    search.type('Playwright Python')
    page.keyboard.press("Enter")

    page.wait_for_timeout(3000)  # wait 3 sec
    browser.close()
