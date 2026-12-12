from selenium.webdriver.remote.webdriver import WebDriver
from pages.login_page.interactions import LoginInteractions

class LoginActions:
    
    def __init__(self, driver: WebDriver):
        self.login_interactions = LoginInteractions(driver)

    def login(self, username, password):
        self.login_interactions.fill_username(username)
        self.login_interactions.fill_password(password)
        self.login_interactions.click_login_button()