
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


# Essa classe centraliza os métodos do Selenium para serem
# reutilizados pelas demais páginas do projeto.
# Veja o README.md :D


class BasePage:

    def __init__(self, driver: WebDriver, timeout: int):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def navigate(self, url: str) -> None:
        self.driver.get(url)

    def wait_for_visible(
        self, locator: tuple[str, str]
    ) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(
        self, locator: tuple[str, str]
    ) -> WebElement:
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait_for_clickable(locator)
        element.click()

    def fill(
        self, locator: tuple[str, str], value: str
    ) -> None:
        element = self.wait_for_clickable(locator)

        element.click()
        element.clear()
        element.send_keys(value)

    def get_text(self, locator: tuple[str, str]) -> str:
        element = self.wait_for_visible(locator)
        return element.text

    def select_by_value(
        self, locator: tuple[str, str], value: str
    ) -> None:

        def select_option(driver):
            element = EC.element_to_be_clickable(locator)(driver)

            if not element:
                return False

            try:
                Select(element).select_by_value(value)
                return True
            except NoSuchElementException:
                return False

        self.wait.until(select_option)
