import time
from playwright.sync_api import sync_playwright, expect

def verify_app():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Wait for the app to be ready (since we are running it via start.sh)
        # We assume the app is running on localhost:3000
        # Retry logic manually implemented or rely on playwright timeouts
        print("Navigating to Dashboard...")
        try:
            page.goto("http://localhost:3000")
            page.wait_for_load_state("networkidle")
        except Exception as e:
            print(f"Failed to load page: {e}")
            # It might be that the server isn't up yet if we just started it.
            # But in this environment, I need to start it again if it was killed.
            return

        # Check Dashboard Title
        expect(page.get_by_text("Amazon Overseas WMS")).to_be_visible()
        expect(page.get_by_text("Inventory Status")).to_be_visible()
        print("Dashboard verified.")

        # Screenshot Dashboard
        page.screenshot(path="verification/dashboard.png")

        # Navigate to Products
        page.get_by_text("Products").click()
        expect(page.get_by_text("Product Management")).to_be_visible()
        print("Products page verified.")

        # Screenshot Products
        page.screenshot(path="verification/products.png")

        browser.close()

if __name__ == "__main__":
    verify_app()
