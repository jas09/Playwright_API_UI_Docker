# python -m pytest test_pytest_bdd_orderTransaction_test.py -v --html=report.html
import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from Utils.apiBaseFramework import APIUtils
from PageObject.LoginPage import LoginPage

scenarios('features/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright,username,password,shared_data):
    user_credentials = {}
    user_credentials["userEmail"] = username
    user_credentials["userPassword"] = password
    api_utils = APIUtils()
    api_response = api_utils.createOrder(playwright, user_credentials)
    shared_data["api_utils"] = api_utils
    shared_data["orderIds"] = api_response["orderIds"]
    shared_data["token"] = api_response["token"]
    shared_data["payload"] = api_response["payload"]
    shared_data["productOrderIds"] = api_response["productOrderIds"]

@given('the user is on landing page')
def user_on_landing_page(browserInstance,shared_data):
    loginPage = LoginPage(browserInstance)
    shared_data["loginPage"] = loginPage


@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username,password,shared_data):
    loginPage = shared_data["loginPage"]
    dashBoardPage = loginPage.login(username, password)
    shared_data["dashBoardPage"] = dashBoardPage

@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    dashBoardPage = shared_data["dashBoardPage"]
    orderHistoryPage = dashBoardPage.selectOrderNavigate()
    shared_data["orderHistoryPage"] = orderHistoryPage


@then('all created orders should be verified successfully')
def orders_verified_successfully(shared_data):
    orderIds = shared_data["orderIds"]
    for orderId in orderIds:
        orderHistoryPage = shared_data["orderHistoryPage"]
        orderDetailsPage = orderHistoryPage.selectOrder(orderId)
        orderDetailsPage.verifyOrderMessage()
        orderDetailsPage.backToOrders()

@then('orders are deleted successfully')
def orders_deleted_successfully(shared_data):
    orderIds = shared_data["orderIds"]
    for orderId in orderIds:
        orderHistoryPage = shared_data["orderHistoryPage"]
        orderHistoryPage.deleteOrder(orderId)

@then('order id should match API response')
def order_id_matching_api_response(shared_data):
    orderIds = shared_data["orderIds"]
    orderHistoryPage = shared_data["orderHistoryPage"]
    orderHistoryPage.waitForOrdersToLoad()
    for orderId in orderIds:
        assert orderHistoryPage.isOrderPresent(orderId), f"{orderId} not found in orders history"

@then('product details should match API response')
def product_details_matching_api_response(shared_data,playwright):
    api_utils = shared_data["api_utils"]
    token = shared_data["token"]
    orderIds = shared_data["orderIds"]
    orderHistoryPage = shared_data["orderHistoryPage"]
    for orderId in orderIds:
        api_response = api_utils.getOrderDetails(playwright,token,orderId)
        expected_product = api_response["data"]["productName"]
        orderDetailsPage = orderHistoryPage.selectOrder(orderId)
        actual_product = orderDetailsPage.getProductName()
        assert actual_product == expected_product, \
            f"Expected '{expected_product}' but found '{actual_product}'"
        orderDetailsPage.backToOrders()

