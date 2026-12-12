from core.base_page import BasePage
from pages.login_page.elements import LoginElements


class LoginInteractions(BasePage):

    def open_login_page(self, url: str) -> None:
        self.navigate(url)

    def fill_username(self, username: str) -> None:
        self.fill(LoginElements.USERNAME_INPUT, username)

    def fill_password(self, password: str) -> None:
        self.fill(LoginElements.PASSWORD_INPUT, password)

    def click_login_button(self) -> None:
        self.click(LoginElements.LOGIN_BUTTON)
