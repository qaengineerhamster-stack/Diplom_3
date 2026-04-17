from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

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

    def click(self, locator, timeout=10):
        element = self.wait_for_clickable(locator, timeout)
        element.click()

    def click_js(self, locator, timeout=10):
        element = self.wait_for_presence(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)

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