import pytest
from playwright.sync_api import Playwright
from PageObject.RegistrationPage import RegistrationPage
from Utils.apiBaseFramework import APIUtils
from Utils.Registration_data_generator import generate_user_data, save_customerData, save_credentials

# python -m pytest test_framework_web_api_with_registration_browser_context.py --browser_name chrome --url_key Registration -v -n 5 --reruns 2 --tracing on --html=report.html

@pytest.mark.regression
@pytest.mark.parametrize("user_index", range(10))
def test_e2e_web_api(playwright: Playwright, user_index, browserInstance):

    print(f"Executing E2E test for user {user_index + 1}")

    # Generate a new user
    user_data = generate_user_data()

    # Register customer
    registrationPage = RegistrationPage(browserInstance)
    loginPage = registrationPage.register_user(user_data)

    # Save credentials after successful registration
    save_credentials(user_data)
    save_customerData(user_data)

    # Create order using the newly registered user's credentials
    api_user_credentials = {"userEmail": user_data["email"],"userPassword": user_data["password"]}

    api_utils = APIUtils()
    api_response = api_utils.createOrder(playwright, api_user_credentials)
    orderIds = api_response["orderIds"]

    # Login with the same newly registered user
    dashBoardPage = loginPage.login(user_data["email"],user_data["password"])

    # Save authenticated browser state
    # dashBoardPage.context.storage_state(path="auth.json")

    # Navigate to Order History
    orderHistoryPage = dashBoardPage.selectOrderNavigate()

    # Verify orders
    for orderId in orderIds:
        orderDetailsPage = orderHistoryPage.selectOrder(orderId)
        orderDetailsPage.verifyOrderMessage()
        orderDetailsPage.backToOrders()

    # Delete orders
    for orderId in orderIds:
        orderHistoryPage.deleteOrder(orderId)