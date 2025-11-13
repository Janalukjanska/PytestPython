from .orderDetails import OrderDetailsPage


class OrdersHistoryPage:

    def __init__(self, page):
        self.page = page

    def selectOrder(self, orderId):
        # Find order
        lastOrderRow = self.page.locator("tr").filter(has_text=orderId)
        # Click view
        lastOrderRow.get_by_role("button", name="View").click()
        ordersDetailsPage = OrderDetailsPage(self.page)
        return ordersDetailsPage
