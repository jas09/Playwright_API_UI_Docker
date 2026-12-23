import time
# nikhil.chatterjee@example.com
# Nikhil.chatterjee123

from playwright.sync_api import Playwright, expect

def test_debug(playwright:Playwright):
    browser = playwright.chromium.launch(channel="chrome",headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("rohan.singh@example.com")
    page.get_by_placeholder("enter your passsword").fill("Rohan.singh123")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name = "Sign Out").click()


