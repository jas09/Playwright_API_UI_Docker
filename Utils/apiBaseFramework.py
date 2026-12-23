import json
from playwright.sync_api import Playwright

with open('Data/payLoad.json') as f:
    ordersPayload = json.load(f)
    # print("ordersPayLoad is :",ordersPayload)

class APIUtils:

    def getToken(self,playwright:Playwright,user_credentials):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/auth/login",data={"userEmail":user_credentials["userEmail"],"userPassword":user_credentials["userPassword"]})
        assert response.ok
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self,playwright:Playwright,user_credentials):
        token = self.getToken(playwright,user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/order/create-order",
                                 data=ordersPayload,headers={"Authorization":token,"Content-Type":"application/json"})
        response_body = response.json()
        return {
            "orderIds": response_body["orders"],
            "productOrderIds": response_body["productOrderId"],
            "message": response_body["message"],
            "token": token,
            "payload": ordersPayload,
            "response": response_body
        }

    def getOrderDetails(self,playwright:Playwright,token,orderId):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        orderDetailsResponse = api_request_context.get(url=f"/api/ecom/order/get-orders-details?id={orderId}",headers={"Authorization":token,"Content-Type":"application/json"})
        return orderDetailsResponse.json()