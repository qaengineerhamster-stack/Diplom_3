import allure

from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage


class TestMainFunctionality:
    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor_button_opens_constructor(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_feed_button()
        main_page.click_constructor_button()

        assert main_page.is_visible(MainPageLocators.CONSTRUCTOR_HEADER)

    @allure.title("Переход по клику на Лента заказов")
    def test_click_feed_button_opens_feed(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_feed_button()

        assert main_page.is_visible(MainPageLocators.FEED_HEADER)

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно")
    def test_click_ingredient_opens_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_ingredient()

        assert main_page.is_modal_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_click_close_button_closes_modal(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_ingredient()
        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title("При добавлении ингредиента счетчик увеличивается")
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        counter_before = main_page.get_ingredient_counter()
        main_page.add_bun_and_filling_to_order()
        counter_after = main_page.get_ingredient_counter()

        assert counter_after > counter_before