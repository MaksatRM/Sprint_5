from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from data import BASE_URL, LOGIN_URL, PROFILE_URL, EXISTING_EMAIL, EXISTING_PASSWORD
from locators import MainPageLocators, LoginPageLocators, ProfilePageLocators


class TestProfile:

    def login(self, driver):
        driver.get(LOGIN_URL)

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(EXISTING_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

    def test_go_to_personal_account(self, driver):
        self.login(driver)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(PROFILE_URL)
        )

        assert driver.current_url == PROFILE_URL

    def test_go_from_profile_to_constructor_by_constructor_button(self, driver):
        self.login(driver)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(PROFILE_URL)
        )

        driver.find_element(*MainPageLocators.CONSTRUCTOR).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_go_from_profile_to_constructor_by_logo(self, driver):
        self.login(driver)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(PROFILE_URL)
        )

        driver.find_element(*MainPageLocators.LOGO).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_logout_from_profile(self, driver):
        self.login(driver)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )

        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.url_to_be(LOGIN_URL)
        )

        assert driver.current_url == LOGIN_URL