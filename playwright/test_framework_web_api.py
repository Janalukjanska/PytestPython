import json
# pytest -n 3 --tracing on --html=report.html


import pytest
from playwright.sync_api import Playwright

from pageObjects.login import LoginPage
from utils.apiBase import APIUtils

# Json file -> util -> access into test
with open('data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']


@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    userName = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]


    # Create order -> orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    # Login
    loginPage = LoginPage(browserInstance) #object for LoginPage class
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, userPassword)

    #DashBoard Page
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    ordersDetailsPage = orderHistoryPage.selectOrder(orderId)
    ordersDetailsPage.verifyOrderMessage()
