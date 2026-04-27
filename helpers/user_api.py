import requests

from helpers.user_data import generate_random_user_data
from urls import Urls


PASSWORD = "123456"


# Создаёт пользователя через API и сразу логинит его.
# Используется как helper подготовки предусловия для UI-тестов.
def create_and_login_user():
    user_data = generate_random_user_data(PASSWORD)

    requests.post(
        Urls.REGISTER_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"],
            "name": user_data["name"]
        }
    )

    login_response = requests.post(
        Urls.LOGIN_API,
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        }
    )

    access_token = login_response.json().get("accessToken")
    return user_data, access_token


# Удаляет пользователя по токену.
# Используется в cleanup после UI-тестов.
def delete_user_by_token(access_token):
    return requests.delete(
        Urls.USER_API,
        headers={"Authorization": access_token}
    )