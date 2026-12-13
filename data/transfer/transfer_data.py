from dataclasses import dataclass


@dataclass(frozen=True)
class TransferUser:
    username: str
    password: str
    source_account: str
    destination_account: str
    amount: int


class TransferExpectedResults:
    TRANSFER_SUCCESS_MESSAGE = "Transfer Complete! ${amount:.2f} has been transferred from account #{source_account} to account #{destination_account}. See Account Activity for more details."
    INVALID_ACCOUNT_MESSAGE = "An internal error has occurred and has been logged."


SUCCESS_TRANSFER_USER = TransferUser(
    username="cth03.topaz",
    password="123456",
    source_account="14121",
    destination_account="14232",
    amount=1
)
