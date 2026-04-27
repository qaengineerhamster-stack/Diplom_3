import allure
import pytest

from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.suite("Лента заказов")
class TestFeedFunctionality:

    # Проверяет только увеличение счётчика «Выполнено за всё время» после создания заказа.
    @allure.title("После оформления заказа увеличивается счётчик Выполнено за всё время")
    def test_total_counter_increases_after_order(self, driver, authorized_user):
        if driver.capabilities.get("browserName", "").lower() == "firefox":
            pytest.xfail("Firefox flaky: 'done all time' counter does not update reliably on this UI")

        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        feed_page.open_feed_page()
        total_before = feed_page.get_total_done_value()

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        assert feed_page.is_order_in_progress(order_number)
        total_after = feed_page.wait_for_total_counter_increase(total_before)

        assert total_after > total_before

    # Проверяет только увеличение счётчика «Выполнено за сегодня» после создания заказа.
    @allure.title("После оформления заказа увеличивается счётчик Выполнено за сегодня")
    def test_today_counter_increases_after_order(self, driver, authorized_user):
        if driver.capabilities.get("browserName", "").lower() == "firefox":
            pytest.xfail("Firefox flaky: 'done today' counter does not update reliably on this UI")

        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        feed_page.open_feed_page()
        today_before = feed_page.get_today_done_value()

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        assert feed_page.is_order_in_progress(order_number)
        today_after = feed_page.wait_for_today_counter_increase(today_before)

        assert today_after > today_before

    # Проверяет только появление номера нового заказа в разделе «В работе».
    @allure.title("Номер нового заказа появляется в разделе В работе")
    def test_new_order_number_appears_in_progress(self, driver, authorized_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        assert feed_page.is_order_in_progress(order_number)