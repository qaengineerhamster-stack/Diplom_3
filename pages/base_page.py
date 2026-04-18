from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def refresh_page(self):
        self.driver.refresh()

    def get_current_url(self):
        return self.driver.current_url

    def get_page_source(self):
        return self.driver.page_source

    def get_page_text(self):
        return self.driver.find_element("tag name", "body").text

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_presence(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_invisibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_until(self, condition, timeout=10, poll_frequency=0.5):
        return WebDriverWait(
            self.driver,
            timeout,
            poll_frequency=poll_frequency
        ).until(condition)

    def click(self, locator, timeout=10):
        element = self.wait_for_clickable(locator, timeout)
        element.click()

    def click_js(self, locator, timeout=10):
        element = self.wait_for_presence(locator, timeout)
        self.execute_script("arguments[0].click();", element)

    def set_text(self, locator, value, timeout=10):
        element = self.wait_for_visibility(locator, timeout)
        element.clear()
        element.send_keys(value)

    def get_text(self, locator, timeout=10):
        return self.wait_for_visibility(locator, timeout).text

    def is_visible(self, locator, timeout=5):
        try:
            self.wait_for_visibility(locator, timeout)
            return True
        except Exception:
            return False

    def find_element(self, locator, timeout=10):
        return self.wait_for_presence(locator, timeout)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def scroll_to_element(self, element):
        self.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    def set_local_storage_item(self, key, value):
        self.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);",
            key,
            value
        )

    def drag_and_drop_with_actions(self, source, target):
        ActionChains(self.driver) \
            .move_to_element(source) \
            .pause(0.2) \
            .click_and_hold(source) \
            .pause(0.3) \
            .move_to_element(target) \
            .pause(0.3) \
            .release() \
            .perform()

    def drag_and_drop_with_js(self, source, target):
        self.execute_script("""
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = {
                data: {},
                setData: function(key, value) { this.data[key] = value; },
                getData: function(key) { return this.data[key]; }
            };

            function triggerDragEvent(node, type, dataTransfer) {
                const event = new CustomEvent(type, { bubbles: true, cancelable: true });
                event.dataTransfer = dataTransfer;
                node.dispatchEvent(event);
            }

            triggerDragEvent(source, 'dragstart', dataTransfer);
            triggerDragEvent(target, 'dragenter', dataTransfer);
            triggerDragEvent(target, 'dragover', dataTransfer);
            triggerDragEvent(target, 'drop', dataTransfer);
            triggerDragEvent(source, 'dragend', dataTransfer);
        """, source, target)