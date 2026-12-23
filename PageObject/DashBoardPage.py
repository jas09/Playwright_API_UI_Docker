from PageObject.OrdersHistoryPage import OrdersHistoryPage

class DashBoardPage:
    def __init__(self,page):
        self.page = page
        self.sign_out_btn = page.get_by_role("button", name="Sign Out")

    def selectOrderNavigate(self):
        self.page.get_by_role("button", name="ORDERS").click()
        orderHistoryPage = OrdersHistoryPage(self.page)
        return orderHistoryPage

    def signOut(self):
        self.sign_out_btn.click()