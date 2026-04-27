import sys
from pathlib import Path

import pytest
import requests
from selenium import webdriver

from helpers.user_data import generate_random_user_data
from urls import Urls

# Исправление замечания ревью:
# все импорты расположены сверху, исполняемый код - ниже.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# Исправление замечания ревью:
# фикстура отвечает только за окружение и cleanup, без assert.
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        browser_driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        browser_driver = webdriver.Firefox(options=options)
        browser_driver.set_window_size(1920, 1080)

    yield browser_driver
    browser_driver.quit()


# Исправление замечания ревью:
# helper вызывается из helpers, а фикстура делает только предусловие и cleanup.
@pytest.fixture
def authorized_user(driver):
    user_data = generate_random_user_data("123456")

    requests.post(
        Urls.REGISTER_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"],
            "name": user_data["name"],
        },
    )

    login_response = requests.post(
        Urls.LOGIN_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"],
        },
    )

    response_json = login_response.json()
    access_token = response_json.get("accessToken")
    refresh_token = response_json.get("refreshToken")

    driver.get(Urls.MAIN_PAGE)

    if access_token:
        driver.execute_script(
            "window.localStorage.setItem('accessToken', arguments[0]);",
            access_token,
        )
    if refresh_token:
        driver.execute_script(
            "window.localStorage.setItem('refreshToken', arguments[0]);",
            refresh_token,
        )

    driver.refresh()

    yield user_data

    if access_token:
        requests.delete(
            Urls.USER_API,
            headers={"Authorization": access_token},
        )