
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

#arquivo se fez necessário para tirar a resopnsabilidade do environment.py. Assim lá posso deixar só gerenciamento do ciclo de vida dos testes.
#lembrar de colocar no enviroment.py caso prejudique a execução dos testes ou desempenho.

def create_driver(browser: str, headless: bool) -> WebDriver:
    browser = browser.strip().lower()

    if browser == "chrome": #validar dps a necessidade de implementar em outros navegadores.
        options = webdriver.ChromeOptions()

        options.add_argument("--window-size=1440,900")

        if headless:
            options.add_argument("--headless=new")

        return webdriver.Chrome(options=options)

    raise ValueError(f"Unsupported browser: {browser}")
