from core.base_page import BasePage
from pages.login_page.elements import LoginElements


class LoginQuestions(BasePage):

    def get_error_message(self) -> str:
        return self.get_text(LoginElements.ERROR_MESSAGE)