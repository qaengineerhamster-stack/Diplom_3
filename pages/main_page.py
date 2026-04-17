from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Urls


class MainPage(BasePage):
    def open_main_page(self):
        self.driver.get(Urls.MAIN_PAGE)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    def click_constructor_button(self):
        self.click_js(MainPageLocators.CONSTRUCTOR_TAB, 20)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    def click_feed_button(self):
        self.click_js(MainPageLocators.FEED_TAB, 20)
        self.wait_for_visibility(MainPageLocators.FEED_HEADER, 20)

    def click_ingredient(self):
        ingredient = self.wait_for_presence(MainPageLocators.BUN_INGREDIENT, 20)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ingredient)
        self.driver.execute_script("arguments[0].click();", ingredient)

    def is_modal_opened(self):
        return self.is_visible(MainPageLocators.MODAL_TITLE, 20)

    def close_modal(self):
        self.click_js(MainPageLocators.MODAL_CLOSE_BUTTON, 20)

    def is_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.MODAL, 20)

    def _get_counter_from_element(self, locator):
        elements = self.driver.find_elements(*locator)
        if not elements:
            return 0
        text = elements[0].text.strip()
        return int(text) if text.isdigit() else 0

    def get_ingredient_counter(self):
        return self._get_counter_from_element(MainPageLocators.BUN_COUNTER)

    def _drag_via_actions(self, source, target):
        ActionChains(self.driver) \
            .move_to_element(source) \
            .pause(0.2) \
            .click_and_hold(source) \
            .pause(0.2) \
            .move_to_element(target) \
            .pause(0.2) \
            .release() \
            .perform()

    def _drag_via_js(self, source, target):
        self.driver.execute_script("""
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = {
                data: {},
                setData: function(key, value) { this.data[key] = value; },
                getData: function(key) { return this.data[key]; }
            };

            function triggerDragEvent(node, type, dataTransfer) {
                const event = new CustomEvent(type, {bubbles: true, cancelable: true});
                event.dataTransfer = dataTransfer;
                node.dispatchEvent(event);
            }

            triggerDragEvent(source, 'dragstart', dataTransfer);
            triggerDragEvent(target, 'dragenter', dataTransfer);
            triggerDragEvent(target, 'dragover', dataTransfer);
            triggerDragEvent(target, 'drop', dataTransfer);
            triggerDragEvent(source, 'dragend', dataTransfer);
        """, source, target)

    def _drag_ingredient(self, ingredient_locator, counter_locator):
        source = self.wait_for_presence(ingredient_locator, 20)
        target = self.wait_for_presence(MainPageLocators.CONSTRUCTOR_DROP_CONTAINER, 20)

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", source)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)

        before = self._get_counter_from_element(counter_locator)

        try:
            self._drag_via_actions(source, target)
        except Exception:
            pass

        after_actions = self._get_counter_from_element(counter_locator)
        if after_actions > before:
            return

        self._drag_via_js(source, target)

        WebDriverWait(self.driver, 15).until(
            lambda d: self._get_counter_from_element(counter_locator) > before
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
        return ''.join(ch for ch in text if ch.isdigit())

    def close_order_modal(self):
        self.click_js(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON, 20)