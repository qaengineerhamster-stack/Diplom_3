from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Urls


class MainPage(BasePage):
    def open_main_page(self):
        self.open_page(Urls.MAIN_PAGE)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    def click_constructor_button(self):
        self.click_js(MainPageLocators.CONSTRUCTOR_TAB, 20)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    def click_feed_button(self):
        self.click_js(MainPageLocators.FEED_TAB, 20)
        self.wait_for_visibility(MainPageLocators.FEED_HEADER, 20)

    def click_ingredient(self):
        self.click_js(MainPageLocators.BUN_INGREDIENT, 20)
        self.wait_for_visibility(MainPageLocators.MODAL_TITLE, 20)

    def is_modal_opened(self):
        return self.is_visible(MainPageLocators.MODAL_TITLE, 10)

    def close_modal(self):
        self.click_js(MainPageLocators.MODAL_CLOSE_BUTTON, 20)

    def is_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.MODAL, 20)

    def _get_counter_from_element(self, locator):
        elements = self.find_elements(locator)
        if not elements:
            return 0

        text = elements[0].text.strip()
        return int(text) if text.isdigit() else 0

    def get_ingredient_counter(self):
        return self._get_counter_from_element(MainPageLocators.BUN_COUNTER)

    def _drag_ingredient(self, ingredient_locator, counter_locator):
        source = self.find_element(ingredient_locator, 20)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_CONTAINER, 20)

        self.scroll_to_element(source)
        self.scroll_to_element(target)

        before = self._get_counter_from_element(counter_locator)

        try:
            self.drag_and_drop_with_actions(source, target)
        except Exception:
            pass

        after_actions = self._get_counter_from_element(counter_locator)
        if after_actions > before:
            return

        self.drag_and_drop_with_js(source, target)

        self.wait_until(
            lambda driver: self._get_counter_from_element(counter_locator) > before,
            timeout=15
        )

    def add_bun_and_filling_to_order(self):
        self._drag_ingredient(
            MainPageLocators.BUN_INGREDIENT,
            MainPageLocators.BUN_COUNTER
        )
        self._drag_ingredient(
            MainPageLocators.FILLING_INGREDIENT,
            MainPageLocators.FILLING_COUNTER
        )

    def click_order_button(self):
        self.click_js(MainPageLocators.ORDER_BUTTON, 20)

    def get_order_number(self):
        text = self.get_text(MainPageLocators.ORDER_NUMBER, 25).strip()
        return "".join(ch for ch in text if ch.isdigit())

    def close_order_modal(self):
        self.click_js(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON, 20)
        self.wait_for_invisibility(MainPageLocators.MODAL, 20)