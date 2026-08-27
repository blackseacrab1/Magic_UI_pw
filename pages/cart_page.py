import re
from playwright.sync_api import expect
import allure
from pages.base_page import BasePage


class CartPage(BasePage):
    page_url = "/shop/cart"

    @allure.step("Check product is in cart")
    def check_product_in_cart(self, product_name: str):
        expect(self.page).to_have_url(re.compile(r".*/shop/cart.*"))
        expect(
            self.page.get_by_role("link", name=re.compile(product_name))
        ).to_be_visible(timeout=10000)
