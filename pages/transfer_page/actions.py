from selenium.webdriver.remote.webdriver import WebDriver
from pages.transfer_page.interactions import TransferInteractions


class TransferActions:

    def __init__(self, driver: WebDriver, timeout: int):
        self.interactions = TransferInteractions(driver, timeout)

    def open_transfer_page(self) -> None:
        self.interactions.click_transfer_funds_link()

    def fill_transfer_form(
        self,
        amount: int | str,
        source_account: str,
        destination_account: str
    ) -> None:
        self.interactions.fill_amount(amount)
        self.interactions.select_source_account(source_account)
        self.interactions.select_destination_account(destination_account)

    def submit_transfer_form(self) -> None:
        self.interactions.click_transfer_button()
