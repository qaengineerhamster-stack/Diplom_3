import random
import string

from data import UserData


def generate_random_user_data():
    random_string = "".join(random.choices(string.ascii_lowercase, k=8))
    return {
        "email": f"test_{random_string}@mail.com",
        "password": UserData.PASSWORD,
        "name": f"name_{random_string}"
    }