from playwright.sync_api import Page, Playwright, expect
from Utils.apiBase import APIUtils
import pytest
import os

fakePayLoadResponse = {"data":[],"message":"No Orders"}


# def intercept_response(route):
#     route.fulfill(json=fakePayLoadResponse)

# harsh.patil1@example.com
# Harsh.patil123


# def intercept_request(route):
#     route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6b033b79f1e24e33a3c24c6f")


def test_NetworkMocking_responseLevel(playwright:Playwright):
    browser = playwright.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("pooja.sharma@example.com")
    page.get_by_placeholder("enter your passsword").fill("Shield@0005")
    page.get_by_role("button", name="login").click()
    # page.route(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*",handler=intercept_response)
    page.route(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*",
               handler=lambda route:route.fulfill(json=fakePayLoadResponse))
    page.get_by_role("button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)

def test_NetworkMocking_requestLevel(playwright:Playwright):
    browser = playwright.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("aishwarya.rao@example.com")
    page.get_by_placeholder("enter your passsword").fill("Aishwarya.rao123")
    page.get_by_role("button", name="login").click()
    # page.route(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", handler=intercept_request)
    page.route(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",
               handler=lambda route:route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6b033b79f1e24e33a3c24c6f"))
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button",name="View").first.click()
    message = page.locator(".blink_me").text_content()
    print(message)




def test_NetworkMocking_routeAbort(playwright: Playwright):

    browser = playwright.chromium.launch(channel="chrome",headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        page.goto("https://rahulshettyacademy.com/client")
        page.get_by_placeholder("email@example.com").fill(os.environ["TEST_EMAIL"])
        page.get_by_placeholder("enter your passsword").fill(os.environ["TEST_PASSWORD"])
        page.get_by_role("button", name="login").click()

        # Step 1: Create request handler
        def intercept_request(route):
            print("Intercepted URL:", route.request.url)
            print("Aborting Orders API request")

            # Step 2: Simulate network failure
            route.abort(error_code="internetdisconnected")

        # Step 3: Register network interception
        page.route(url="**/api/ecom/order/get-orders-for-customer/*",handler=intercept_request)

        # Step 4: Trigger Orders API and observe failure
        with page.expect_event("requestfailed",predicate=lambda request:"/api/ecom/order/get-orders-for-customer/" in request.url) as request_info:
            page.get_by_role("button", name="ORDERS").click()

        # Step 5: Retrieve failed request
        failed_request = request_info.value

        print("Failed Request:", failed_request.url)
        print("Failure Reason:", failed_request.failure)

        # Step 6: Validate request failed
        assert failed_request.failure is not None
        print("Verified: Orders API request failed")
        print("Page Content:",page.locator("body").inner_text())

    finally:
        browser.close()

# Bypassing Login code with local storage
@pytest.mark.skip
def test_session_storage(playwright:Playwright):
    api_utils = APIUtils()
    get_token = api_utils.getToken(playwright)
    # browser = playwright.chromium.launch(headless=False)
    browser = playwright.chromium.launch(channel="chrome",headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.add_init_script(f"""localStorage.setItem('token','{get_token}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()
