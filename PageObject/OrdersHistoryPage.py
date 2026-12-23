from PageObject.OrderDetailsPage import OrderDetailsPage
class OrdersHistoryPage:
    def __init__(self,page):
        self.page = page

    def getOrderRow(self,orderId):
        return self.page.locator("tr").filter(has_text=orderId)

    def waitForOrdersToLoad(self):
        return self.page.locator("tbody tr").first.wait_for(timeout=10000)

    def isOrderPresent(self,orderId):
        return self.getOrderRow(orderId).count() > 0

    def selectOrder(self,orderId):
        row = self.getOrderRow(orderId)
        row.get_by_role("button", name="View").click()
        orderDetailsPage = OrderDetailsPage(self.page)
        return orderDetailsPage

    def deleteOrder(self,orderId):
        row = self.getOrderRow(orderId)
        row.get_by_role("button", name="Delete").click()