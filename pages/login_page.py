from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage
from urls import Urls


class LoginPage(BasePage):
    # Page Object страницы логина.
    # Использует только методы BasePage и не обращается к driver напрямую.

    def open_login_page(self):
        self.open_page(Urls.LOGIN_PAGE)

    def login(self, email, password):
        self.wait_for_visibility(LoginPageLocators.EMAIL_INPUT, 20)
        self.wait_for_invisibility(LoginPageLocators.MODAL_OVERLAY, 10)

        self.set_text(LoginPageLocators.EMAIL_INPUT, email, 20)
        self.set_text(LoginPageLocators.PASSWORD_INPUT, password, 20)
        self.click_js(LoginPageLocators.LOGIN_BUTTON, 20)

        self.wait_until(
            lambda driver: "/login" not in self.get_current_url(),
            timeout=20
        )