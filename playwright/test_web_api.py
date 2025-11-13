import pytest
from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

with open('data/credentials.json') as f:
    import json
    test_data = json.load(f)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright:Playwright, user_credentials):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #Create order -> orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    #Login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name = "Login").click()


    #Orders history page -> order is present
    #Click on Orders
    page.get_by_role("button", name = "ORDERS").click()
    #Find order
    lastOrderRow = page.locator("tr").filter(has_text = orderId)
    #Click view
    lastOrderRow.get_by_role("button", name = "View").click()
    #assert Thank you for Shopping With Us
    expect(page.get_by_text("Thank you for Shopping With Us")).to_be_visible()
    context.close()

