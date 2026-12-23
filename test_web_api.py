from playwright.sync_api import Playwright, expect
from Utils.apiBase import APIUtils

# abhishek.pillai@example.com
# Abhishek.pillai123

def test_e2e_web_api(playwright:Playwright):
    #browser = playwright.chromium.launch(headless=False)
    browser = playwright.chromium.launch(channel="chrome",headless=False)
    context = browser.new_context()
    page = context.new_page()

    #create Order --> oderID
    api_utils = APIUtils()
    orderIds = api_utils.createOrder(playwright)

    #Login and navigate to Orders page
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("abhishek.pillai@example.com")
    page.get_by_placeholder("enter your passsword").fill("Abhishek.pillai123")
    page.get_by_role("button",name="login").click()
    page.get_by_role("button", name="ORDERS").click()

    #orders History page --> order is present & then delete them
    for orderId in orderIds:
        row = page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button",name="View").click()
        expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
        page.get_by_role("button", name="ORDERS").click()
    for orderId in orderIds:
        row = page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button", name="Delete").click()
    context.close()