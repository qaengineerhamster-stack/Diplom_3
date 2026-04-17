from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def login(self, email, password):
        self.wait_for_visibility(LoginPageLocators.EMAIL_INPUT, 20)
        self.wait_for_invisibility((By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]"), 10)

        self.set_text(LoginPageLocators.EMAIL_INPUT, email, 20)
        self.set_text(LoginPageLocators.PASSWORD_INPUT, password, 20)

        self.click_js(LoginPageLocators.LOGIN_BUTTON, 20)

        WebDriverWait(self.driver, 20).until(
            lambda d: "/login" not in d.current_url
        )