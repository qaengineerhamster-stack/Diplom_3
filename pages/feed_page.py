import re

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage
from urls import Urls


class FeedPage(BasePage):
    def open_feed_page(self):
        self.open_page(Urls.FEED_PAGE)
        self.wait_for_visibility(FeedPageLocators.FEED_HEADER, 20)
        self.wait_for_visibility(FeedPageLocators.FEED_ORDERS_SECTION, 20)

    def _normalize_number(self, value):
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        return digits.lstrip("0") or digits

    def _safe_int_from_text(self, locator):
        text = self.get_text(locator, 20).strip()
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    def get_total_done_value(self):
        return self._safe_int_from_text(FeedPageLocators.TOTAL_DONE_COUNTER)

    def get_today_done_value(self):
        return self._safe_int_from_text(FeedPageLocators.TODAY_DONE_COUNTER)

    def wait_for_total_counter_increase(self, previous_value):
        def _counter_increased(driver):
            self.open_feed_page()
            current_value = self.get_total_done_value()
            return current_value if current_value > previous_value else False

        return self.wait_until(_counter_increased, timeout=40, poll_frequency=2)

    def wait_for_today_counter_increase(self, previous_value):
        def _counter_increased(driver):
            self.open_feed_page()
            current_value = self.get_today_done_value()
            return current_value if current_value > previous_value else False

        return self.wait_until(_counter_increased, timeout=40, poll_frequency=2)

    def _extract_numbers_from_text(self, text):
        normalized_numbers = []
        for found in re.findall(r"\d+", text):
            normalized = self._normalize_number(found)
            if normalized:
                normalized_numbers.append(normalized)
        return normalized_numbers

    def _get_in_progress_text(self):
        header = self.wait_for_visibility(FeedPageLocators.IN_PROGRESS_HEADER, 20)
        parent = header.find_element("xpath", "./parent::*")
        return parent.text.strip()

    def is_order_in_progress(self, order_number):
        expected = self._normalize_number(order_number)

        def _order_appeared(driver):
            self.open_feed_page()

            section_text = self._get_in_progress_text()
            section_numbers = self._extract_numbers_from_text(section_text)
            if expected in section_numbers:
                return True

            page_text_numbers = self._extract_numbers_from_text(self.get_page_text())
            if expected in page_text_numbers:
                return True

            page_source_numbers = self._extract_numbers_from_text(self.get_page_source())
            if expected in page_source_numbers:
                return True

            return False

        return self.wait_until(_order_appeared, timeout=60, poll_frequency=2)