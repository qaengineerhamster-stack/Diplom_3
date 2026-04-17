import random
import string
import sys
from pathlib import Path

import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import UserData
from urls import Urls


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
    else:
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(
            service=FirefoxService("/opt/homebrew/bin/geckodriver"),
            options=options
        )
        driver.set_window_size(1920, 1080)

    yield driver
    driver.quit()


@pytest.fixture
def generate_random_user_data():
    random_string = ''.join(random.choices(string.ascii_lowercase, k=8))
    return {
        "email": f"test_{random_string}@mail.com",
        "password": UserData.PASSWORD,
        "name": f"name_{random_string}"
    }


@pytest.fixture
def authorized_user(driver, generate_random_user_data):
    user_data = generate_random_user_data

    register_response = requests.post(
        Urls.REGISTER_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"],
            "name": user_data["name"]
        }
    )
    assert register_response.status_code == 200, (
        f"Не удалось зарегистрировать пользователя: {register_response.text}"
    )

    login_response = requests.post(
        Urls.LOGIN_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        }
    )
    assert login_response.status_code == 200, (
        f"Не удалось залогиниться: {login_response.text}"
    )

    access_token = login_response.json()["accessToken"]
    refresh_token = login_response.json()["refreshToken"]

    driver.get(Urls.MAIN_PAGE)

    driver.execute_script(
        """
        window.localStorage.setItem('accessToken', arguments[0]);
        window.localStorage.setItem('refreshToken', arguments[1]);
        """,
        access_token,
        refresh_token
    )

    driver.refresh()

    yield user_data

    requests.delete(
        Urls.USER_API,
        headers={"Authorization": access_token}
    )