
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#essa classe aqui foi pensada para "centralizar" os métodos do selenium pra serem usados nas outras páginas, ações e etc. 
#fica mais organizado, veja o README.md :D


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
