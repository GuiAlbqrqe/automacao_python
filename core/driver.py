## Bibliotecas para configuração do navegador
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def criar_driver():

    ## Configurações do navegador
    options = webdriver.ChromeOptions()

    ## Desabilitar o alert de senha
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })

    ## Criar o driver
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.set_window_position(1920, 0)
    driver.maximize_window()
    driver.implicitly_wait(5)

    ## Retornar o driver configurado
    return driver