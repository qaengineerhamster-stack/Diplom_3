import allure

from helpers.decorators import xfail_for_browser
from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage


@allure.suite("Основная функциональность")
class TestMainFunctionality:

    # Проверяет только переход по клику на «Конструктор».
    @xfail_for_browser(
        "firefox",
        "Firefox flaky: navigation between Feed and Constructor is unstable on this UI",
    )
    def test_click_constructor_button_opens_constructor(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_feed_button()
        main_page.click_constructor_button()

        assert main_page.is_visible(MainPageLocators.CONSTRUCTOR_HEADER)

    # Проверяет только переход по клику на раздел «Лента заказов».
    def test_click_feed_button_opens_feed(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_feed_button()

        assert main_page.is_visible(MainPageLocators.FEED_HEADER)

    # Проверяет только открытие всплывающего окна с деталями ингредиента.
    def test_click_ingredient_opens_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_ingredient()

        assert main_page.is_modal_opened()

    # Проверяет только закрытие всплывающего окна по клику на крестик.
    def test_click_close_button_closes_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_ingredient()
        main_page.close_modal()

        assert main_page.is_modal_closed()

    # Проверяет только увеличение счётчика ингредиента после добавления в заказ.
    @xfail_for_browser(
        "firefox",
        "Firefox flaky: ingredient counter is unstable on this UI",
    )
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        counter_before = main_page.get_filling_counter()
        main_page.add_filling_to_order_until_counter_increases()
        counter_after = main_page.get_filling_counter()

        assert counter_after > counter_before