from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from data import BASE_URL
from locators import MainPageLocators


class TestConstructor:

    def test_go_to_sauces_section(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.text_to_be_present_in_element(MainPageLocators.CURRENT_TAB, "Соусы")
        )

        current_tab = driver.find_element(*MainPageLocators.CURRENT_TAB)

        assert current_tab.text == "Соусы"

    def test_go_to_fillings_section(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.text_to_be_present_in_element(MainPageLocators.CURRENT_TAB, "Начинки")
        )

        current_tab = driver.find_element(*MainPageLocators.CURRENT_TAB)

        assert current_tab.text == "Начинки"

    def test_go_to_buns_section(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.text_to_be_present_in_element(MainPageLocators.CURRENT_TAB, "Соусы")
        )

        driver.find_element(*MainPageLocators.BUNS_TAB).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.text_to_be_present_in_element(MainPageLocators.CURRENT_TAB, "Булки")
        )

        current_tab = driver.find_element(*MainPageLocators.CURRENT_TAB)

        assert current_tab.text == "Булки"