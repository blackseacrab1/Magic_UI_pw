from playwright.sync_api import expect
import allure
from pages.base_page import BasePage


class MainPage(BasePage):
    page_url = "/shop"

    @allure.step("Open Desks category")
    def open_desks_category(self):
        self.page.get_by_role("menuitem", name="Categories").hover()
        self.page.get_by_role("menuitem", name="Desks").click()

    @allure.step("Check that Desks category is opened")
    def check_desks_category_opened(self):
        expect(self.page).to_have_url(
            "http://testshop.qa-practice.com/shop/category/desks-1"
        )
        expect(
            self.page.get_by_role("link", name="Customizable Desk").first
        ).to_be_visible()

    @allure.step("Open product by name")
    def open_product(self, name: str):
        self.page.get_by_role("link", name=name).first.click()
