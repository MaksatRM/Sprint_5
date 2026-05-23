from selenium.webdriver.common.by import By


class MainPageLocators:
    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT = (By.XPATH, ".//*[text()='Личный Кабинет']")
    CONSTRUCTOR = (By.XPATH, ".//*[text()='Конструктор']")
    LOGO = (By.XPATH, ".//*[contains(@class, 'AppHeader_header__logo')]")

    # Разделы конструктора
    BUNS_TAB = (By.XPATH, ".//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']")
    CURRENT_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]/span")


class RegisterPageLocators:
    # Страница регистрации
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following::input[1]")
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following::input[1]")
    PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")
    PASSWORD_ERROR = (By.XPATH, ".//*[text()='Некорректный пароль']")


class LoginPageLocators:
    # Страница входа
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following::input[1]")
    PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']")


class ForgotPasswordPageLocators:
    # Страница восстановления пароля
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")


class ProfilePageLocators:
    # Личный кабинет
    LOGOUT_BUTTON = (By.XPATH, ".//*[text()='Выход']")
    PROFILE_LINK = (By.XPATH, ".//*[text()='Профиль']")