import re
import time

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage
from urls import Urls


class FeedPage(BasePage):
    # Page Object страницы «Лента заказов».
    # Использует только методы BasePage и не обращается к driver напрямую.

    def open_feed_page(self):
        self.open_page(Urls.FEED_PAGE)
        self.wait_for_visibility(FeedPageLocators.FEED_HEADER, 20)
        self.wait_for_visibility(FeedPageLocators.FEED_ORDERS_SECTION, 20)

    def _normalize_number(self, value):
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        return digits.lstrip("0") or digits

    def _safe_int_from_text(self, locator):
        text = self.get_text(locator, 10).strip()
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    def get_total_done_value(self):
        return self._safe_int_from_text(FeedPageLocators.TOTAL_DONE_COUNTER)

    def get_today_done_value(self):
        return self._safe_int_from_text(FeedPageLocators.TODAY_DONE_COUNTER)

    # Ожидает увеличение счётчика «Выполнено за всё время».
    def wait_for_total_counter_increase(self, previous_value):
        max_value = previous_value

        for _ in range(24):  # до ~120 секунд
            try:
                self.open_feed_page()
                current_value = self.get_total_done_value()
                max_value = max(max_value, current_value)
                if current_value > previous_value:
                    return current_value
            except Exception:
                pass

            time.sleep(5)

        raise TimeoutError(
            f"Total counter did not increase. Previous={previous_value}, max_seen={max_value}"
        )

    # Ожидает увеличение счётчика «Выполнено за сегодня».
    def wait_for_today_counter_increase(self, previous_value):
        max_value = previous_value

        for _ in range(24):  # до ~120 секунд
            try:
                self.open_feed_page()
                current_value = self.get_today_done_value()
                max_value = max(max_value, current_value)
                if current_value > previous_value:
                    return current_value
            except Exception:
                pass

            time.sleep(5)

        raise TimeoutError(
            f"Today counter did not increase. Previous={previous_value}, max_seen={max_value}"
        )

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

        for _ in range(30):  # до ~60 секунд
            try:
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
            except Exception:
                pass

            time.sleep(2)

        return False