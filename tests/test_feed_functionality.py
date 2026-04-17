import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage


class TestFeedFunctionality:
    def reload_feed_page(self, feed_page):
        feed_page.open_feed_page()

    @allure.title("После оформления заказа увеличивается счетчик Выполнено за все время")
    def test_total_counter_increases_after_order(self, driver, authorized_user):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        self.reload_feed_page(feed_page)
        total_before = feed_page.get_total_done_value()

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        main_page.get_order_number()
        main_page.close_order_modal()

        total_after = feed_page.wait_for_total_counter_increase(total_before)

        assert total_after > total_before

    @allure.title("После оформления заказа увеличивается счетчик Выполнено за сегодня")
    def test_today_counter_increases_after_order(self, driver, authorized_user):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        self.reload_feed_page(feed_page)
        today_before = feed_page.get_today_done_value()

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        main_page.get_order_number()
        main_page.close_order_modal()

        today_after = feed_page.wait_for_today_counter_increase(today_before)

        assert today_after > today_before

    @allure.title("Номер нового заказа появляется в разделе В работе")
    def test_new_order_number_appears_in_progress(self, driver, authorized_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        main_page.open_main_page()
        main_page.add_bun_and_filling_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open_feed_page()

        assert feed_page.is_order_in_progress(order_number)