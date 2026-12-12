from selenium.webdriver.remote.webdriver import WebDriver
from pages.login_page.interactions import LoginInteractions


class LoginActions:

    def __init__(self, driver: WebDriver, timeout: int):
        self.interactions = LoginInteractions(driver, timeout)

    def open_login_page(self, url: str) -> None:
        self.interactions.open_login_page(url)

    def login(self, username: str, password: str) -> None:
        self.interactions.fill_username(username)
        self.interactions.fill_password(password)
        self.interactions.click_login_button()