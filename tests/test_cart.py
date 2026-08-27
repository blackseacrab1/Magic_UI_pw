import allure


@allure.feature("Cart")
def test_add_product_to_cart(main_page, product_page, cart_page):
    main_page.open()
    main_page.open_product("Customizable Desk")
    product_page.check_title("Customizable Desk")
    product_page.add_to_cart()
    product_page.check_add_to_cart_dialog("Customizable Desk")
    product_page.proceed_to_checkout()
    cart_page.check_product_in_cart("Customizable Desk")
