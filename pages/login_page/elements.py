from selenium.webdriver.common.by import By

class LoginElements: 

    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")

    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[value='Log In']")

    ERROR_MESSAGE = (By.CLASS_NAME, "error")