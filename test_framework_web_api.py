import json
import pytest
from playwright.sync_api import Playwright
from PageObject.LoginPage import LoginPage
from Utils.apiBaseFramework import APIUtils

# python -m pytest test_framework_web_api.py --browser_name chrome --url_key Login -v -n 5 --reruns 2 --record_video --alluredir=allure-results
# python -m pytest test_framework_web_api.py --browser_name chrome --url_key Login -v -n 5 --reruns 2 --alluredir=allure-results
# python -m pytest test_framework_web_api.py --browser_name chrome --url_key Login -v -n 5 --reruns 2 --tracing on --html=report.html

with open('Data/user_credentials.json') as f:
    test_data = json.load(f)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials',user_credentials_list)
def test_e2e_web_api(playwright:Playwright,user_credentials,browserInstance):

    userName = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]

    #create Order --> oderID
    api_utils = APIUtils()
    api_response = api_utils.createOrder(playwright,user_credentials)
    orderIds = api_response["orderIds"]

    #Login and navigate to Orders page
    loginPage = LoginPage(browserInstance)
    dashBoardPage = loginPage.login(userName,userPassword)

    orderHistoryPage = dashBoardPage.selectOrderNavigate()
    ## Verify all created orders
    for orderId in orderIds:
        orderDetailsPage = orderHistoryPage.selectOrder(orderId)
        orderDetailsPage.verifyOrderMessage()
        orderDetailsPage.backToOrders()

    # Delete all created orders
    for orderId in orderIds:
        orderHistoryPage.deleteOrder(orderId)