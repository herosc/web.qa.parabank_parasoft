from selenium.webdriver.common.by import By


class TransferElements:

    TRANSFER_FUNDS_LINK = (By.LINK_TEXT, "Transfer Funds")

    AMOUNT_INPUT = (By.ID, "amount")
    SOURCE_ACCOUNT_SELECT = (By.ID, "fromAccountId")
    DESTINATION_ACCOUNT_SELECT = (By.ID, "toAccountId")
    TRANSFER_BUTTON = (By.CSS_SELECTOR, "input[value='Transfer']")

    TRANSFER_RESULT = (By.ID, "showResult")
    TRANSFER_AMOUNT_RESULT = (By.ID, "amountResult")
    SOURCE_ACCOUNT_RESULT = (By.ID, "fromAccountIdResult")
    DESTINATION_ACCOUNT_RESULT = (By.ID, "toAccountIdResult")

    ERROR_MESSAGE = (By.CSS_SELECTOR, "#showError > p.error")
