from core.base_page import BasePage
from pages.accounts_page.elements import AccountsElements


class AccountsQuestions(BasePage):

    def get_page_title(self) -> str:
        return self.get_text(AccountsElements.PAGE_TITLE)

    def get_customer_name(self) -> str:
        return self.get_text(AccountsElements.CUSTOMER_NAME_LABEL).removeprefix("Welcome ").removesuffix(".")

    def get_account_id(self) -> str:
        return self.get_text(AccountsElements.ACCOUNT_ID_NUMBER)