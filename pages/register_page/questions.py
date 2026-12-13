from core.base_page import BasePage
from pages.register_page.elements import RegistrationElements

class RegistrationQuestions(BasePage):

    def get_welcome_message(self) -> str:
        return self.get_text(RegistrationElements.WELCOME_MESSAGE)

    def get_duplicate_username_error(self) -> str:
        return self.get_text(
            RegistrationElements.DUPLICATE_USERNAME_ERROR
        ).strip()