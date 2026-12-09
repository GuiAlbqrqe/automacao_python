from selenium.webdriver.common.by import By

campo_login = "user-name"
campo_senha = "password"
botao_logar = "login-button"
texto_erro = ".error-message-container"
titulo_pagina_logada = ".title"

texto_erro_correto = "Epic sadface: Username and password do not match any user in this service"

def fazer_login(driver, user, senha):
    ## Digitar um usuário
    elemento_email = driver.find_element(By.ID , campo_login)
    elemento_email.send_keys(user)

    ## Digitar a senha
    elemento_senha = driver.find_element(By.ID , campo_senha)
    elemento_senha.send_keys(senha)

    driver.find_element(By.ID , botao_logar).click()

def recuperar_mensagem_erro(driver):
    ## Validar que uma mensagem de erro aparece
    return driver.find_element(By.CSS_SELECTOR, texto_erro).text

def recuperar_titulo_pagina(driver):
    return  driver.find_element(By.CSS_SELECTOR, titulo_pagina_logada).text