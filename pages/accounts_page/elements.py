from selenium.webdriver.common.by import By

class AccountsElements: 

    CUSTOMER_NAME_LABEL = (By.CLASS_NAME, "smallText")
    PAGE_TITLE = (By.CLASS_NAME, "title")

    ACCOUNT_ID_NUMBER = (By.CSS_SELECTOR, "a[href^='activity.htm?id=']")