from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from data import REGISTER_URL, LOGIN_URL, NAME, generate_email, generate_password, generate_short_password
from locators import RegisterPageLocators


class TestRegistration:

    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)

        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(NAME)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(LOGIN_URL)
        )

        assert driver.current_url == LOGIN_URL

    def test_registration_with_short_password_shows_error(self, driver):
        driver.get(REGISTER_URL)

        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(NAME)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_short_password())
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)
        )

        assert error.text == "Некорректный пароль"