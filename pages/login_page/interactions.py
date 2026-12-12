from core.base_page import BasePage
from pages.login_page.elements import LoginElements

class LoginInteractions(BasePage):

    def fill_username(self, username):
        self.send_keys(LoginElements.USERNAME_INPUT, username)

    def fill_password(self, password):
        self.send_keys(LoginElements.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click(LoginElements.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginElements.LOGIN_ERROR_MESSAGE)