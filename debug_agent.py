from playwright.sync_api import sync_playwright
import time

def run():
    print("Starting debug run...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox'])
        page = browser.new_page()
        print("Navigating...")
        try:
            page.goto("http://112.6.197.25:7734", timeout=30000)
            print("Page loaded.")
            page.fill("input[type='text']", "admin")
            page.fill("input[type='password']", "88888888")
            print("Filled form.")
            # Click generic button
            page.click("button")
            print("Clicked login.")
            page.wait_for_load_state("networkidle")
            print("Login complete.")
        except Exception as e:
            print(f"Error: {e}")
        browser.close()
        print("Browser closed.")

if __name__ == "__main__":
    run()
