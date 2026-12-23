from playwright.sync_api import expect

class OrderDetailsPage:
    def __init__(self,page):
        self.page = page

    def getOrderId(self):
        return

    def getProductName(self):
        return self.page.locator(".title").text_content().strip()

    def verifyOrderMessage(self):
        expect(self.page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")

    def backToOrders(self):
        self.page.go_back()