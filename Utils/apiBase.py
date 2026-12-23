from playwright.sync_api import Playwright

ordersPayload = {"orders": [{
            "country": "Australia",
            "productOrderedId": "6960eae1c941646b7a8b3ed3"
        },{
            "country": "India",
            "productOrderedId": "6960eac0c941646b7a8b3e68"
        },{
            "country": "Albania",
            "productOrderedId": "6960ea76c941646b7a8b3dd5"
        }]}

class APIUtils:

    def getToken(self,playwright:Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/auth/login",data={"userEmail":"abhishek.pillai@example.com","userPassword":"Abhishek.pillai123"})
        assert response.ok
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self,playwright:Playwright,):
        token = self.getToken(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/order/create-order",
                                 data=ordersPayload,headers={"Authorization":token,"Content-Type":"application/json"})
        print(response.json())
        response_body = response.json()
        print("Create Order Response:", response_body)
        orderIds = response_body["orders"]
        return orderIds