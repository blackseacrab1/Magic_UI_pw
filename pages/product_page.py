from playwright.sync_api import expect
import allure
from pages.base_page import BasePage


class ProductPage(BasePage):

    @allure.step("Check product title")
    def check_title(self, title: str):
        expect(self.page.get_by_role("heading", name=title)).to_be_visible()

    @allure.step("Add product to cart")
    def add_to_cart(self):
        self.find("#add_to_cart").click()

    @allure.step("Check add to cart dialog")
    def check_add_to_cart_dialog(self, product_name: str):
        dialog = self.page.get_by_role("dialog")
        expect(dialog).to_be_visible(timeout=10000)
        expect(dialog).to_contain_text(product_name)

    @allure.step("Proceed to checkout from dialog")
    def proceed_to_checkout(self):
        self.page.get_by_role("button", name="Proceed to Checkout").click()
