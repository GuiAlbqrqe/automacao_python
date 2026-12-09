from behave import given, when, then
from pages import login_page
import time

URL = "https://www.saucedemo.com"

@given(u'que o usuário esteja na página de login')
def abrir_pagina_login(context):
    context.driver.get(URL)
   

@when(u'o login for realizado com o usuário "{usuario}" e a senha "{senha}"')
def fazer_login(context, usuario, senha):
    login_page.fazer_login(context.driver, usuario, senha)
   

@then(u'a página de produtos com o titulo "{titulo_esperado}" deve ser acessada')
def validar_acesso(context, titulo_esperado):
   titulo = login_page.recuperar_titulo_pagina(context.driver)
   assert titulo == titulo_esperado


@then(u'a mensagem de erro "{mensagem_erro_esperada}" deve aparecer')
def validar_mensagem_erro(context, mensagem_erro_esperada):
    mensagem_erro_tela = login_page.recuperar_mensagem_erro(context.driver)
    # time.sleep(5)
    assert mensagem_erro_tela == mensagem_erro_esperada, \
    f"O texto esta errado, o que veio da aplicação é: {mensagem_erro_tela}"

    