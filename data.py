import random


BASE_URL = "https://stellarburgers.education-services.ru/"
LOGIN_URL = BASE_URL + "login"
REGISTER_URL = BASE_URL + "register"
FORGOT_PASSWORD_URL = BASE_URL + "forgot-password"
PROFILE_URL = BASE_URL + "account/profile"

NAME = "Максат"

EXISTING_EMAIL = "maxatkurgambayev43777@yandex.ru"
EXISTING_PASSWORD = "1234567"


def generate_email():
    random_number = random.randint(100, 999)
    return f"maxatkurgambayev43{random_number}@yandex.ru"


def generate_password():
    return "123456"


def generate_short_password():
    return "12345"