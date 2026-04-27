from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    # Базовый page object.
    # Все прямые обращения к driver вынесены сюда для переиспользования в наследниках.

    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_any_elements_located(locator)
        )
        return self.driver.find_elements(*locator)

    def wait_for_visibility(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_invisibility(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def click(self, locator, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def click_js(self, locator, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)

    def set_text(self, locator, text, timeout=20):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=20):
        return self.find_element(locator, timeout).text

    def is_visible(self, locator, timeout=10):
        try:
            return self.wait_for_visibility(locator, timeout).is_displayed()
        except Exception:
            return False

    def wait_until(self, condition, timeout=20, poll_frequency=0.5):
        return WebDriverWait(
            self.driver,
            timeout,
            poll_frequency=poll_frequency
        ).until(condition)

    def get_current_url(self):
        return self.driver.current_url

    def get_page_text(self):
        return self.driver.find_element("tag name", "body").text

    def get_page_source(self):
        return self.driver.page_source

    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    def drag_and_drop_with_actions(self, source, target):
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def drag_and_drop_with_hold(self, source, target, x_offset=0, y_offset=0):
        actions = ActionChains(self.driver)
        actions.move_to_element(source)
        actions.click_and_hold(source)
        actions.pause(0.4)
        actions.move_to_element(target)
        actions.move_by_offset(x_offset, y_offset)
        actions.pause(0.4)
        actions.release()
        actions.perform()

    def drag_and_drop_with_offset_to_center(self, source, target):
        actions = ActionChains(self.driver)
        actions.move_to_element(source)
        actions.click_and_hold(source)
        actions.pause(0.4)
        actions.move_to_element_with_offset(target, 10, 10)
        actions.pause(0.4)
        actions.release()
        actions.perform()

    def drag_and_drop_with_js(self, source, target):
        script = """
        const source = arguments[0];
        const target = arguments[1];

        const dataTransfer = new DataTransfer();

        source.dispatchEvent(new DragEvent('dragstart', { bubbles: true, dataTransfer }));
        target.dispatchEvent(new DragEvent('dragenter', { bubbles: true, dataTransfer }));
        target.dispatchEvent(new DragEvent('dragover', { bubbles: true, dataTransfer }));
        target.dispatchEvent(new DragEvent('drop', { bubbles: true, dataTransfer }));
        source.dispatchEvent(new DragEvent('dragend', { bubbles: true, dataTransfer }));
        """
        self.driver.execute_script(script, source, target)