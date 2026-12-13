from core.base_page import BasePage
from pages.transfer_page.elements import TransferElements


class TransferInteractions(BasePage):

    def click_transfer_funds_link(self) -> None:
        self.click(TransferElements.TRANSFER_FUNDS_LINK)

    def fill_amount(self, amount: int | str) -> None:
        self.fill(TransferElements.AMOUNT_INPUT, str(amount))

    def select_source_account(self, account_id: str) -> None:
        self.select_by_value(TransferElements.SOURCE_ACCOUNT_SELECT, account_id)

    def select_destination_account(self, account_id: str) -> None:
        self.select_by_value(TransferElements.DESTINATION_ACCOUNT_SELECT, account_id)

    def click_transfer_button(self) -> None:
        self.click(TransferElements.TRANSFER_BUTTON)
