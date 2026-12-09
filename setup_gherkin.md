Passo 1: Atualizar o requirements.txt

  selenium
  webdriver-manager
  behave

  Passo 2: Instalar o Behave (com a venv ativada)

  .\venv\Scripts\activate
  pip install -r requirements.txt
  behave --version

  (Ou só pip install behave. A versão atual é a 1.3.3.)

  Passo 3: Corrigir a espera no core/driver.py

  Depois de driver.maximize_window(), acrescente:

      driver.set_window_position(1920, 0)
      driver.maximize_window()
      driver.implicitly_wait(5)   # espera até 5s o elemento aparecer antes de dar erro

  Dá para usar isso em aula para falar de testes instáveis (flaky).

  Passo 4: Criar a estrutura do Behave

  O Behave não tem um comando de "init". A estrutura é criada à mão, e ele procura por convenção a pasta features/ com uma subpasta steps/:

  New-Item -ItemType Directory -Force features\steps
  New-Item -ItemType File features\login.feature, features\environment.py, features\steps\login_steps.py

  Como fica a estrutura:

  automacao_python/
  ├── core/driver.py
  ├── pages/login_page.py          ← não muda
  ├── features/
  │   ├── login.feature            ← cenários em Gherkin (português)
  │   ├── environment.py           ← abre e fecha o navegador (hooks)
  │   └── steps/
  │       └── login_steps.py       ← liga o texto do Gherkin ao código Python
  └── requirements.txt

  Passo 5: features/login.feature

  A primeira linha, # language: pt, é o que permite escrever Dado, Quando e Então:

  # language: pt
  Funcionalidade: Login no Sauce Demo
    Como usuário da loja
    Quero fazer login no sistema
    Para acessar a página de produtos

    Contexto:
      Dado que estou na página de login

    Cenário: Login com dados corretos
      Quando eu faço login com usuário "standard_user" e senha "secret_sauce"
      Então devo ver a página com o título "Products"

    Cenário: Login com dados errados
      Quando eu faço login com usuário "usuario_invalido" e senha "qualquer_coisa"
      Então devo ver a mensagem de erro "Epic sadface: Username and password do not match any user in this service"

  Passo 6: features/environment.py

  Faz o papel das linhas driver = criar_driver() que hoje estão nos scripts, e passa a fechar o navegador no final:

  from core.driver import criar_driver


  def before_scenario(context, scenario):
      ## Roda ANTES de cada cenário: abre o navegador
      context.driver = criar_driver()


  def after_scenario(context, scenario):
      ## Roda DEPOIS de cada cenário: fecha o navegador
      context.driver.quit()

  Passo 7: features/steps/login_steps.py

  Aqui entra o código dos scripts antigos, separado em passos. Os decoradores continuam em inglês (given, when, then), mas o texto entre aspas precisa ser idêntico à frase do .feature. O "{usuario}" captura o
  valor e o passa como parâmetro da função.

  from behave import given, when, then
  from pages import login_page

  URL = "https://www.saucedemo.com"


  @given("que estou na página de login")
  def step_abrir_pagina_login(context):
      context.driver.get(URL)


  @when('eu faço login com usuário "{usuario}" e senha "{senha}"')
  def step_fazer_login(context, usuario, senha):
      login_page.fazer_login(context.driver, usuario, senha)


  @then('devo ver a página com o título "{titulo_esperado}"')
  def step_validar_titulo(context, titulo_esperado):
      titulo = login_page.recuperar_titulo_pagina(context.driver)
      assert titulo == titulo_esperado, \
          f"O titulo retornado foi: {titulo}"


  @then('devo ver a mensagem de erro "{mensagem_esperada}"')
  def step_validar_mensagem_erro(context, mensagem_esperada):
      mensagem_erro = login_page.recuperar_mensagem_erro(context.driver)
      assert mensagem_erro == mensagem_esperada, \
          f"O texto esta errado, o que veio da aplicação é: {mensagem_erro}"

  Passo 8: Rodar

  Sempre a partir da raiz do projeto:

  behave                                  # roda tudo
  behave features/login.feature           # um arquivo
  behave -n "dados corretos"              # um cenário pelo nome
  behave --dry-run                        # confere se todos os steps existem, sem abrir o navegador

  - Steps que faltam: se um aluno escrever uma frase sem step correspondente, o Behave mostra o código do step pronto para colar. É um bom momento para mostrar isso em aula.
  - Acentos quebrados no terminal: se aparecerem, rode $env:PYTHONIOENCODING="utf-8" antes do behave.

  Passo 9: Limpar

  Quando os cenários passarem, apague login_dados_corretos.py e login_dados_errados.py. Agora eles estão nos dois cenários do .feature.

  ---

  Extra para a aula: Esquema do Cenário

  É a parte que mostra o ganho do BDD: vários casos de teste usando os mesmos steps, sem escrever Python novo. Acrescente isto ao final do login.feature:

    Esquema do Cenário: Login inválido com vários usuários
      Quando eu faço login com usuário "<usuario>" e senha "<senha>"
      Então devo ver a mensagem de erro "<mensagem>"

      Exemplos:
        | usuario         | senha        | mensagem                                                                  |
        | standard_user   | senha_errada | Epic sadface: Username and password do not match any user in this service |
        | locked_out_user | secret_sauce | Epic sadface: Sorry, this user has been locked out.                       |