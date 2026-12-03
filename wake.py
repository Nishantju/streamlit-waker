from playwright.sync_api import sync_playwright

URLS = [
    "https://projects-dashboard1.streamlit.app",
    "https://multi-modal-bioprocess-digital-twin.streamlit.app",
    "https://omnix-ai.streamlit.app"
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for url in URLS:
        page = browser.new_page()
        try:
            page.goto(url, timeout=60000)
            btn = page.get_by_role("button", name="Yes, get this app back up!")
            if btn.count():
                btn.click()
            page.wait_for_timeout(30000)
            print("OK:", url)
        except Exception as e:
            print("FAILED:", url, e)
        page.close()
    browser.close()