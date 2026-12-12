from core.base_page import BasePage
from pages.register_page.elements import RegistrationElements

class RegistrationInteractions(BasePage):

    def open_registration_page(self, url: str) -> None:
        self.navigate(url)

    def fill_first_name(self, first_name: str) -> None:
        self.fill(RegistrationElements.FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name: str) -> None:
        self.fill(RegistrationElements.LAST_NAME_INPUT, last_name)

    def fill_address(self, address: str) -> None:
        self.fill(RegistrationElements.ADDRESS_INPUT, address)

    def fill_city(self, city: str) -> None:
        self.fill(RegistrationElements.CITY_INPUT, city)

    def fill_state(self, state: str) -> None:
        self.fill(RegistrationElements.STATE_INPUT, state)

    def fill_zip_code(self, zip_code: str) -> None:
        self.fill(RegistrationElements.ZIP_CODE_INPUT, zip_code)

    def fill_phone_number(self, phone_number: str) -> None:
        self.fill(RegistrationElements.PHONE_NUMBER_INPUT, phone_number)

    def fill_ssn(self, ssn: str) -> None:
        self.fill(RegistrationElements.SSN_INPUT, ssn)

    def fill_username(self, username: str) -> None:
        self.fill(RegistrationElements.USERNAME_INPUT, username)

    def fill_password(self, password: str) -> None:
        self.fill(RegistrationElements.PASSWORD_INPUT, password)

    def fill_confirm_password(self, confirm_password: str) -> None:
        self.fill(RegistrationElements.CONFIRM_PASSWORD_INPUT, confirm_password)

    def click_register_button(self) -> None:
        self.click(RegistrationElements.REGISTER_BUTTON)