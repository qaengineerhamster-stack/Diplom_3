import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Urls


class MainPage(BasePage):
    # Исправление замечания ревью:
    # каждому методу Page Object добавлена аннотация allure.step.

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_page(Urls.MAIN_PAGE)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    @allure.step("Перейти в раздел Конструктор")
    def click_constructor_button(self):
        self.click_js(MainPageLocators.CONSTRUCTOR_TAB, 20)
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADER, 20)

    @allure.step("Перейти в раздел Лента заказов")
    def click_feed_button(self):
        self.click_js(MainPageLocators.FEED_TAB, 20)
        self.wait_for_visibility(MainPageLocators.FEED_HEADER, 20)

    @allure.step("Кликнуть по ингредиенту")
    def click_ingredient(self):
        self.click_js(MainPageLocators.BUN_INGREDIENT, 20)
        self.wait_for_visibility(MainPageLocators.MODAL_TITLE, 20)

    @allure.step("Проверить, что модальное окно открылось")
    def is_modal_opened(self):
        return self.is_visible(MainPageLocators.MODAL_TITLE, 10)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click_js(MainPageLocators.MODAL_CLOSE_BUTTON, 20)

    @allure.step("Проверить, что модальное окно закрылось")
    def is_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.MODAL, 20)

    @allure.step("Получить значение счётчика ингредиента")
    def _get_counter_from_element(self, locator):
        elements = self.find_elements(locator)
        if not elements:
            return 0

        text = elements[0].text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Получить значение счётчика булки")
    def get_ingredient_counter(self):
        return self._get_counter_from_element(MainPageLocators.BUN_COUNTER)

    @allure.step("Получить значение счётчика начинки")
    def get_filling_counter(self):
        return self._get_counter_from_element(MainPageLocators.FILLING_COUNTER)

    @allure.step("Перетащить ингредиент в конструктор")
    def _drag_ingredient(self, ingredient_locator, target_locator):
        source = self.find_element(ingredient_locator, 20)
        target = self.find_element(target_locator, 20)

        self.scroll_to_element(source)
        self.scroll_to_element(target)

        browser_name = self.driver.capabilities.get("browserName", "").lower()

        if browser_name == "firefox":
            strategies = [
                lambda: self.drag_and_drop_with_offset_to_center(source, target),
                lambda: self.drag_and_drop_with_hold(source, target, 0, 60),
                lambda: self.drag_and_drop_with_hold(source, target, 30, 30),
                lambda: self.drag_and_drop_with_hold(source, target, -30, 30),
                lambda: self.drag_and_drop_with_hold(source, target, 0, 100),
                lambda: self.drag_and_drop_with_js(source, target),
            ]

            for strategy in strategies:
                try:
                    strategy()
                    return
                except Exception:
                    continue

            return

        try:
            self.drag_and_drop_with_actions(source, target)
            return
        except Exception:
            pass

        try:
            self.drag_and_drop_with_hold(source, target)
            return
        except Exception:
            pass

        self.drag_and_drop_with_js(source, target)

    @allure.step("Добавить булку и начинку в заказ")
    def add_bun_and_filling_to_order(self):
        self._drag_ingredient(
            MainPageLocators.BUN_INGREDIENT,
            MainPageLocators.CONSTRUCTOR_DROP_CONTAINER,
        )
        self._drag_ingredient(
            MainPageLocators.FILLING_INGREDIENT,
            MainPageLocators.CONSTRUCTOR_DROP_CONTAINER,
        )

    @allure.step("Добавить только начинку в заказ")
    def add_filling_to_order(self):
        self._drag_ingredient(
            MainPageLocators.FILLING_INGREDIENT,
            MainPageLocators.CONSTRUCTOR_DROP_CONTAINER,
        )

    @allure.step("Добавить начинку в заказ до увеличения счётчика")
    def add_filling_to_order_until_counter_increases(self):
        before = self.get_filling_counter()

        for _ in range(8):
            self.add_filling_to_order()

            try:
                self.wait_until(
                    lambda current_driver: self.get_filling_counter() > before,
                    timeout=8,
                )
                return
            except Exception:
                pass

        raise TimeoutError("Filling counter did not increase after adding ingredient")

    @allure.step("Нажать кнопку Оформить заказ")
    def click_order_button(self):
        self.click_js(MainPageLocators.ORDER_BUTTON, 20)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        text = self.get_text(MainPageLocators.ORDER_NUMBER, 25).strip()
        return "".join(ch for ch in text if ch.isdigit())

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click_js(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON, 20)
        self.wait_for_invisibility(MainPageLocators.MODAL, 20)