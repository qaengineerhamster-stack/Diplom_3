import random
import string


# Генерирует случайные данные пользователя.
# Это helper, а не фикстура, потому что здесь нет предусловий/постусловий теста.
def generate_random_user_data(password):
    random_string = "".join(random.choices(string.ascii_lowercase, k=8))
    return {
        "email": f"test_{random_string}@mail.com",
        "password": password,
        "name": f"name_{random_string}"
    }