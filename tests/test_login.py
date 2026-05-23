from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from data import BASE_URL, REGISTER_URL, FORGOT_PASSWORD_URL, EXISTING_EMAIL, EXISTING_PASSWORD
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators, ForgotPasswordPageLocators


class TestLogin:

    def login(self, driver):
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(EXISTING_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    def test_login_from_main_page_button(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

        self.login(driver)

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_login_from_personal_account_button(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

        self.login(driver)

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_login_from_registration_form(self, driver):
        driver.get(REGISTER_URL)

        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

        self.login(driver)

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver):
        driver.get(FORGOT_PASSWORD_URL)

        driver.find_element(*ForgotPasswordPageLocators.LOGIN_LINK).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

        self.login(driver)

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL