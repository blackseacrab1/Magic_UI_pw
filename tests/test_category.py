import allure


@allure.feature("Catalog")
def test_open_desks_category(main_page):
    main_page.open()
    main_page.open_desks_category()
    main_page.check_desks_category_opened()
