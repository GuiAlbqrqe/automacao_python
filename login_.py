## Bibliotecas para automação
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException
import time

## Variaveis globais
URL = "https://www.saucedemo.com"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


options = webdriver.ChromeOptions()

# desabilitar o alert de senha
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})

## Criar um driver para o browser automatizado
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)
driver.maximize_window()

## Vamos começar o teste!

## Acessar a página
driver.get(URL)

## Digitar um usuário
driver.find_element(By.ID, "user-name").send_keys(USERNAME)

## Digitar a senha
driver.find_element(By.ID, "password").send_keys(PASSWORD)

## Clicar no botão de login
driver.find_element(By.ID, "login-button").click()

## Validar que estamos na nova tela - Utilizando o "Products"
titulo_tela_logado = driver.find_element(By.CLASS_NAME, "title")

titulo = titulo_tela_logado.text

assert titulo == "Products", \
    f"O título retornado foi: {titulo}" # Mensagem customizada para quando o teste falha

print("Qual o nome da minha url?")
print(driver.current_url)

minha_url = driver.current_url
## validar que a url é correta
assert minha_url == "https://www.saucedemo.com/inventory.html", \
    f"A URL retornado foi: {minha_url}" # Mensagem customizada para quando o teste falha


# .clck
# .sendtext
# .text

## Validar o titulo correto da tela ("Products")
## Validar que depois do login a URL da página tem "Inventory.html"
## Iniciar o padrão de page OBJECT (Criar uma classe para guardar os elementos e métodos customizados.)