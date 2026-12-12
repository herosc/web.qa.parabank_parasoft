from core.base_page import BasePage
from pages.register_page.elements import RegistrationElements

class RegistrationQuestions(BasePage):

    def get_error_message(self) -> str:
        return self.get_text(RegistrationElements.ERROR_MESSAGE)