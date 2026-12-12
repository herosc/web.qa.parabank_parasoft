from selenium.webdriver.common.by import By

class LoginElements: 

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")

    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[value='Log In']")

    LOGIN_ERROR_MESSAGE = (By.CLASS_NAME, "error")