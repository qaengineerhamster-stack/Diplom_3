import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from urls import Urls


class FeedPage(BasePage):
    FEED_PAGE_ROOT = (By.TAG_NAME, "body")

    TOTAL_DONE_COUNTER = (
        By.XPATH,
        "//*[contains(text(), 'Выполнено за все время')]/following-sibling::*[1]"
    )

    TODAY_DONE_COUNTER = (
        By.XPATH,
        "//*[contains(text(), 'Выполнено за сегодня')]/following-sibling::*[1]"
    )

    ORDER_NUMBERS = (
        By.XPATH,
        "//*[self::li or self::p or self::span or self::div]"
    )

    def open_feed_page(self):
        self.driver.get(Urls.FEED_PAGE)
        WebDriverWait(self.driver, 20).until(EC.url_contains("/feed"))
        self.wait_for_visibility(self.FEED_PAGE_ROOT, 20)

    def _normalize_number(self, value):
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        return digits.lstrip("0") or digits

    def _safe_int_from_text(self, locator):
        text = self.get_text(locator, 20).strip()
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    def get_total_done_value(self):
        return self._safe_int_from_text(self.TOTAL_DONE_COUNTER)

    def get_today_done_value(self):
        return self._safe_int_from_text(self.TODAY_DONE_COUNTER)

    def wait_for_total_counter_increase(self, previous_value):
        def _counter_increased(driver):
            self.open_feed_page()
            current_value = self.get_total_done_value()
            return current_value if current_value > previous_value else False

        return WebDriverWait(self.driver, 40, poll_frequency=2).until(_counter_increased)

    def wait_for_today_counter_increase(self, previous_value):
        def _counter_increased(driver):
            self.open_feed_page()
            current_value = self.get_today_done_value()
            return current_value if current_value > previous_value else False

        return WebDriverWait(self.driver, 40, poll_frequency=2).until(_counter_increased)

    def _all_visible_numbers(self):
        numbers = set()

        for element in self.driver.find_elements(*self.ORDER_NUMBERS):
            text = element.text.strip()
            if not text:
                continue

            for found in re.findall(r"\d+", text):
                normalized = self._normalize_number(found)
                if normalized:
                    numbers.add(normalized)

        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        for found in re.findall(r"\d+", body_text):
            normalized = self._normalize_number(found)
            if normalized:
                numbers.add(normalized)

        page_source = self.driver.page_source
        for found in re.findall(r"\d+", page_source):
            normalized = self._normalize_number(found)
            if normalized:
                numbers.add(normalized)

        return numbers

    def is_order_in_progress(self, order_number):
        expected = self._normalize_number(order_number)

        def _order_appeared(driver):
            self.open_feed_page()
            numbers = self._all_visible_numbers()
            return True if expected in numbers else False

        return WebDriverWait(self.driver, 60, poll_frequency=2).until(_order_appeared)