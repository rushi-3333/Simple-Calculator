"""Run with Python Playwright and Chromium. Set BASE_URL to test a local build."""
import os
from playwright.sync_api import sync_playwright, expect

url = os.environ.get("BASE_URL", "https://rushi-3333.github.io/Rushi-Protfolio/demos").rstrip("/") + "/calculator/"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page(viewport={"width": 390, "height": 844})
    page.set_default_timeout(10000)
    page.goto(url, wait_until="domcontentloaded", timeout=90000)
    page.keyboard.type("123")
    page.get_by_role("button", name="Delete last digit").click()
    assert page.locator("#display").input_value() == "12"
    page.keyboard.type("+3=")
    assert page.locator("#display").input_value() == "15"
    browser.close()
