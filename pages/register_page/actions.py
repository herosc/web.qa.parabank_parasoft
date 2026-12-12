from selenium.webdriver.remote.webdriver import WebDriver
from pages.register_page.interactions import RegistrationInteractions

class RegistrationActions:

    def __init__(self, driver: WebDriver, timeout: int):
        self.interactions = RegistrationInteractions(driver, timeout)

    def open_registration_page(self, url: str) -> None:
        self.interactions.open_registration_page(url)

    def fill_registration_form(self, first_name: str, last_name: str, address: str, city: str, state: str, zip_code: str, phone_number: str, ssn: str, username: str, password: str, password_confirmation: str) -> None:
        self.interactions.fill_first_name(first_name)
        self.interactions.fill_last_name(last_name)
        self.interactions.fill_address(address)
        self.interactions.fill_city(city)
        self.interactions.fill_state(state)
        self.interactions.fill_zip_code(zip_code)
        self.interactions.fill_phone_number(phone_number)
        self.interactions.fill_ssn(ssn)
        self.interactions.fill_username(username)
        self.interactions.fill_password(password)
        self.interactions.fill_confirm_password(password_confirmation)

    def submit_registration_form(self) -> None:
        self.interactions.click_register_button()