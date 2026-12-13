
from core.base_page import BasePage
from pages.transfer_page.elements import TransferElements


class TransferQuestions(BasePage):

    def get_confirmation_message(self) -> str:
        message = self.get_text(TransferElements.TRANSFER_RESULT)
        return " ".join(message.split())

    def get_transferred_amount(self) -> str:
        return self.get_text(TransferElements.TRANSFER_AMOUNT_RESULT)

    def get_source_account(self) -> str:
        return self.get_text(TransferElements.SOURCE_ACCOUNT_RESULT)

    def get_destination_account(self) -> str:
        return self.get_text(TransferElements.DESTINATION_ACCOUNT_RESULT)

    def get_error_message(self) -> str:
        return self.get_text(TransferElements.ERROR_MESSAGE).strip()
